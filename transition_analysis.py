"""
Financial Process & System Transition Analysis
Maps information flows, identifies gaps, and produces a
phased transition checklist for a reporting standard change.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

np.random.seed(42)

# ── 1. FINANCIAL INFORMATION FLOWS ───────────────────────────────────────────
print("=" * 60)
print("STEP 1: Financial Information Flow Mapping")
print("=" * 60)

processes = [
    # (process_name, source_system, target_system, data_volume, frequency)
    ('Revenue Recognition',       'CRM',      'GL',       'High',   'Monthly'),
    ('Lease Accounting',          'PMS',      'GL',       'High',   'Monthly'),
    ('Fixed Asset Depreciation',  'FAM',      'GL',       'Medium', 'Monthly'),
    ('Accounts Payable',          'AP',       'GL',       'High',   'Daily'),
    ('Accounts Receivable',       'AR',       'GL',       'High',   'Daily'),
    ('Payroll Processing',        'HRM',      'GL',       'Medium', 'Bi-weekly'),
    ('Inventory Valuation',       'WMS',      'GL',       'Medium', 'Monthly'),
    ('Intercompany Eliminations', 'GL',       'Consol',   'Low',    'Quarterly'),
    ('Tax Provision',             'GL',       'Tax',      'Medium', 'Quarterly'),
    ('Budget vs Actual',          'Budget',   'BI',       'Low',    'Monthly'),
    ('Cash Flow Statement',       'GL',       'Reporting','High',   'Quarterly'),
    ('Segment Reporting',         'GL',       'Reporting','Medium', 'Quarterly'),
    ('Financial Statements',      'Reporting','Audit',    'High',   'Annual'),
    ('Disclosure Notes',          'Multiple', 'Reporting','Medium', 'Quarterly'),
    ('KPI Dashboards',            'BI',       'Mgmt',     'Low',    'Weekly'),
]

flow_df = pd.DataFrame(processes,
    columns=['process','source_system','target_system','data_volume','frequency'])
flow_df['process_id'] = [f'P{i:03d}' for i in range(1, len(flow_df)+1)]

print(flow_df[['process_id','process','source_system','target_system','frequency']].to_string(index=False))
print(f"\nTotal processes mapped: {len(flow_df)}")
print(f"Unique systems involved: {len(set(list(flow_df['source_system']) + list(flow_df['target_system'])))}")

# ── 2. GAP ANALYSIS ──────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 2: Gap Analysis — Current vs. Target State")
print("=" * 60)

gaps = [
    ('P001','Revenue Recognition',   'IFRS 15 requires 5-step model; current uses completion method',     3, 3, 3),
    ('P002','Lease Accounting',       'IFRS 16 requires all leases on balance sheet; AS not required',    3, 3, 3),
    ('P003','Fixed Asset Depreciation','Component accounting required; currently treated as single unit', 2, 2, 2),
    ('P007','Inventory Valuation',    'LIFO not permitted under IFRS; system uses LIFO for 3 categories', 2, 3, 2),
    ('P008','Intercompany Eliminations','Additional disclosure requirements under IFRS',                  1, 2, 1),
    ('P009','Tax Provision',          'Deferred tax methodology differs; IAS 12 vs current approach',     2, 2, 3),
    ('P011','Cash Flow Statement',    'Direct method preferred; classification differences in financing', 2, 1, 2),
    ('P012','Segment Reporting',      'IFRS 8 management approach differs from current geographic basis', 2, 2, 2),
    ('P013','Financial Statements',   'Presentation changes: additional comparative period required',     1, 1, 2),
    ('P014','Disclosure Notes',       'Significantly expanded disclosure requirements under IFRS',        2, 1, 3),
]

gap_df = pd.DataFrame(gaps,
    columns=['process_id','process','gap_description',
             'financial_materiality','system_complexity','implementation_effort'])

gap_df['impact_score'] = (gap_df['financial_materiality'] * 0.4 +
                           gap_df['system_complexity']     * 0.35 +
                           gap_df['implementation_effort'] * 0.25).round(2)

gap_df['priority'] = pd.cut(gap_df['impact_score'],
                              bins=[0, 1.5, 2.2, 3.0],
                              labels=['Low','Medium','High'])

print(gap_df[['process_id','process','impact_score','priority']].sort_values('impact_score', ascending=False).to_string(index=False))
print(f"\nHigh priority gaps: {(gap_df['priority']=='High').sum()}")
print(f"Medium priority gaps: {(gap_df['priority']=='Medium').sum()}")

gap_df.to_csv('outputs/gap_analysis.csv', index=False)

# ── 3. SYSTEM IMPACT ANALYSIS ────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 3: System Impact Analysis")
print("=" * 60)

affected_processes = gap_df['process_id'].tolist()
affected_flows = flow_df[flow_df['process_id'].isin(affected_processes)].copy()
system_impact = {}

for _, row in affected_flows.iterrows():
    for sys in [row['source_system'], row['target_system']]:
        if sys not in system_impact:
            system_impact[sys] = 0
        gap_row = gap_df[gap_df['process_id'] == row['process_id']]
        if not gap_row.empty:
            system_impact[sys] += gap_row['impact_score'].values[0]

sys_df = pd.DataFrame(list(system_impact.items()), columns=['system','cumulative_impact'])
sys_df = sys_df.sort_values('cumulative_impact', ascending=False)
print(sys_df.to_string(index=False))

# ── 4. TRANSITION CHECKLIST ──────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 4: Phased Transition Checklist")
print("=" * 60)

checklist = pd.DataFrame({
    'phase':       ['Phase 1']*5 + ['Phase 2']*5 + ['Phase 3']*4,
    'timeline':    ['Month 1-3']*5 + ['Month 4-6']*5 + ['Month 7-9']*4,
    'task': [
        'Complete current-state process documentation',
        'Identify all affected GL accounts and mappings',
        'Engage IT on system modification requirements',
        'Training: IFRS 15 revenue recognition for finance team',
        'Training: IFRS 16 lease accounting for finance team',
        'Modify revenue recognition logic in CRM/GL interface',
        'Implement right-of-use asset tracking in FAM system',
        'Update inventory valuation method in WMS',
        'Revise deferred tax calculation model',
        'Update segment reporting structure in BI system',
        'Parallel run: produce financial statements under both standards',
        'Validate disclosure notes against IFRS checklist',
        'External auditor review of transition adjustments',
        'Go-live: full IFRS reporting for next fiscal period',
    ],
    'owner':       ['Finance']*3 + ['Finance','Finance',
                    'IT','IT','IT','Finance','IT',
                    'Finance','Finance','External','Finance'],
    'risk_flag':   ['Low','Low','Medium','Low','Low',
                    'High','High','Medium','Medium','Medium',
                    'High','Medium','High','Medium'],
    'status':      ['Pending']*14,
})

print(checklist.to_string(index=False))
checklist.to_csv('outputs/transition_checklist.csv', index=False)

# ── 5. VISUALISATIONS ────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 6))
fig.suptitle('Financial Process Transition Analysis', fontsize=14, fontweight='bold')

# Gap priority distribution
priority_counts = gap_df['priority'].value_counts()
colors = {'High':'red','Medium':'orange','Low':'green'}
axes[0].bar(priority_counts.index,
            priority_counts.values,
            color=[colors[p] for p in priority_counts.index])
axes[0].set_title('Gap Count by Priority')
axes[0].set_ylabel('Number of Gaps')

# System cumulative impact
axes[1].barh(sys_df['system'], sys_df['cumulative_impact'], color='steelblue')
axes[1].set_title('Cumulative Impact by System')
axes[1].set_xlabel('Impact Score')

# Impact matrix heatmap
matrix_data = gap_df[['financial_materiality','system_complexity','implementation_effort']].copy()
matrix_data.index = gap_df['process'].str[:20]
sns.heatmap(matrix_data, annot=True, cmap='RdYlGn_r', ax=axes[2],
            cbar_kws={'label':'Score (1-3)'}, linewidths=0.5)
axes[2].set_title('Gap Impact Matrix')
axes[2].tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig('outputs/transition_analysis.png', dpi=150, bbox_inches='tight')
print("\nVisualisation saved to outputs/transition_analysis.png")
plt.close()

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
