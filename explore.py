import pandas as pd

# ── Load ──────────────────────────────────────────────────────────────────────
print("Loading data...")
df = pd.read_csv('Assessor_-_Appeals_20260221.csv', low_memory=False)
print(f"Shape: {df.shape}")
print()

# ── Basic structure ───────────────────────────────────────────────────────────
print("=== DTYPES ===")
print(df.dtypes)
print()

print("=== NULL COUNTS ===")
print(df.isnull().sum())
print()

# ── Key column distributions ──────────────────────────────────────────────────
print("=== TAX YEAR ===")
print(df['tax_year'].value_counts().sort_index())
print()

print("=== CHANGE (appeal result) ===")
print(df['change'].value_counts())
print()

print("=== TOP 20 AGENT NAMES ===")
print(df['agent_name'].value_counts().head(20))
print()

# ── Reduction amount ──────────────────────────────────────────────────────────
df['mailed_tot'] = pd.to_numeric(df['mailed_tot'].str.replace(r'[$,]', '', regex=True), errors='coerce')
df['certified_tot'] = pd.to_numeric(df['certified_tot'].str.replace(r'[$,]', '', regex=True), errors='coerce')
df['reduction'] = df['mailed_tot'] - df['certified_tot']
df['granted'] = df['reduction'] > 0

print("=== REDUCTION STATS (only where reduction > 0) ===")
print(df[df['reduction'] > 0]['reduction'].describe())
print()

# ── Appeal success rate by year ───────────────────────────────────────────────
print("=== SUCCESS RATE BY YEAR ===")
print(df.groupby('tax_year')['granted'].mean().round(3))
print()

# ── Average reduction by year ─────────────────────────────────────────────────
print("=== AVERAGE REDUCTION BY YEAR (granted appeals only) ===")
print(df[df['granted']].groupby('tax_year')['reduction'].mean().round(0))
print()

# ── Agent setup ───────────────────────────────────────────────────────────────
top_agents = df['agent_name'].value_counts()
top_50_agents = top_agents.head(50).index.tolist()
df['represented'] = df['agent_name'].isin(top_50_agents)

# ── Residential vs Commercial split ──────────────────────────────────────────
df['prop_type'] = df['class'].astype(str).str.startswith('2').map({True: 'residential', False: 'commercial'})

print("=== APPEAL COUNT BY PROPERTY TYPE ===")
print(df['prop_type'].value_counts())
print()

print("=== SUCCESS RATE BY PROPERTY TYPE AND YEAR ===")
print(df.groupby(['tax_year', 'prop_type'])['granted'].mean().round(3).unstack())
print()

print("=== AVG REDUCTION BY PROPERTY TYPE AND YEAR (granted only) ===")
print(df[df['granted']].groupby(['tax_year', 'prop_type'])['reduction'].mean().round(0).unstack())
print()

print("=== SUCCESS RATE: PRO SE vs REPRESENTED, BY PROPERTY TYPE ===")
print(df.groupby(['prop_type', 'represented'])['granted'].mean().round(3))
print()

print("=== AVG REDUCTION: PRO SE vs REPRESENTED, BY PROPERTY TYPE (granted only) ===")
print(df[df['granted']].groupby(['prop_type', 'represented'])['reduction'].mean().round(0))
print()

# ── Top agents by total dollars reduced ──────────────────────────────────────
agent_stats = df[df['granted']].groupby('agent_name').agg(
    total_reduction=('reduction', 'sum'),
    avg_reduction=('reduction', 'mean'),
    num_appeals=('reduction', 'count'),
).sort_values('total_reduction', ascending=False)

print("=== TOP 20 AGENTS BY TOTAL DOLLARS REDUCED ===")
print(agent_stats.head(20).round(0))
print()

print("Done. Review the output above before drawing any conclusions.")