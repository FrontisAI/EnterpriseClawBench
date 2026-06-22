window.ECB_LEADERBOARD_DATA = {
  "meta": {
    "generated_at": null,
    "board_id": "kept120_32combo_current",
    "source": "public release leaderboard data",
    "score_policy": "Strict failure-zero score from primary_fail0, matching the paper figures.",
    "cost_policy": "RMB",
    "notes": [
      "This public dataset contains aggregate leaderboard metrics only; raw prompts, model responses, artifacts, and private run paths are not included."
    ],
    "site_generated_at": "2026-06-22T20:20:40",
    "source_tiers": {
      "leaderboard": "normalized_metrics",
      "task_matrix": "normalized_metrics",
      "class_summary": "normalized_metrics",
      "fig2_funnel": "release_bundle",
      "fig6_artifact_type_heatmap": "release_bundle",
      "fig7_dimension_profile_heatmap": "release_bundle",
      "fig3_benchmark_statistics": "release_bundle"
    },
    "lookup_policy": [
      "release_bundle: curated static assets bundled for the public leaderboard",
      "normalized_metrics: prepared aggregate score, cost, and task tables"
    ]
  },
  "summary": {
    "taskCount": 120,
    "comboCount": 32,
    "harnessCount": 5,
    "taskClassCount": 7,
    "topCombo": "codex/gpt-5.5",
    "topScore": 0.6632416666666667,
    "topCompletion": 1.0,
    "bestCostCombo": "deepagents/gpt-4.1-mini",
    "bestCostPerCompleted": 0.15949499152542373
  },
  "combos": [
    {
      "combo": "codex/gpt-5.5",
      "harness": "codex",
      "harnessLabel": "Codex",
      "model": "gpt-5.5",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.6632416666666667,
      "attributableScore": 0.6632416666666667,
      "completedScore": 0.6744830508474577,
      "ruleAvg": 0.9471064814814815,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 383.685066232,
      "costPerCompleted": 3.1973755519333333,
      "medianSec": 117.24368071556091,
      "avgSec": 138.93895245393117,
      "toolCallAvg": 13.116666666666667,
      "turnAvg": 1.9666666666666666,
      "totalTokens": 0,
      "evidenceWarnings": 50,
      "rank": 1
    },
    {
      "combo": "claudecode/sonnet-4.6",
      "harness": "claudecode",
      "harnessLabel": "Claude Code",
      "model": "sonnet-4.6",
      "planned": 120,
      "completed": 118,
      "failed": 2,
      "completionRate": 0.9833333333333333,
      "primaryScore": 0.6440916666666667,
      "attributableScore": 0.6550084745762713,
      "completedScore": 0.6663017241379311,
      "ruleAvg": 0.9260324186171643,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 326.233095,
      "costPerCompleted": 2.764687245762712,
      "medianSec": 161.76734483242035,
      "avgSec": 275.0150601601197,
      "toolCallAvg": 9.898305084745763,
      "turnAvg": 1.9745762711864407,
      "totalTokens": 0,
      "evidenceWarnings": 51,
      "rank": 2
    },
    {
      "combo": "claudecode/opus-4.6",
      "harness": "claudecode",
      "harnessLabel": "Claude Code",
      "model": "opus-4.6",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.6351333333333334,
      "attributableScore": 0.6351333333333334,
      "completedScore": 0.6514188034188035,
      "ruleAvg": 0.9412731481481482,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 711.0415173600001,
      "costPerCompleted": 5.925345978,
      "medianSec": 214.86611449718475,
      "avgSec": 288.74613988995554,
      "toolCallAvg": 12.258333333333333,
      "turnAvg": 1.9916666666666667,
      "totalTokens": 0,
      "evidenceWarnings": 50,
      "rank": 3
    },
    {
      "combo": "deepagents/sonnet-4.6",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "sonnet-4.6",
      "planned": 120,
      "completed": 113,
      "failed": 7,
      "completionRate": 0.9416666666666667,
      "primaryScore": 0.6318166666666668,
      "attributableScore": 0.6592869565217392,
      "completedScore": 0.6769464285714287,
      "ruleAvg": 0.9351594325045652,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 2,
      "sandboxExcludedN": 5,
      "costRmb": 311.1637125,
      "costPerCompleted": 2.7536611725663716,
      "medianSec": 220.48266124725342,
      "avgSec": 473.73006571710636,
      "toolCallAvg": 11.823008849557523,
      "turnAvg": 12.823008849557523,
      "totalTokens": 0,
      "evidenceWarnings": 39,
      "rank": 4
    },
    {
      "combo": "deepagents/gpt-5.5",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "gpt-5.5",
      "planned": 120,
      "completed": 118,
      "failed": 2,
      "completionRate": 0.9833333333333333,
      "primaryScore": 0.6289000000000001,
      "attributableScore": 0.6395593220338984,
      "completedScore": 0.6505862068965519,
      "ruleAvg": 0.9363229755178908,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 470.62098326,
      "costPerCompleted": 3.9883134174576274,
      "medianSec": 137.54000389575958,
      "avgSec": 201.34946311328372,
      "toolCallAvg": 16.88135593220339,
      "turnAvg": 17.88135593220339,
      "totalTokens": 0,
      "evidenceWarnings": 48,
      "rank": 5
    },
    {
      "combo": "openclaw/sonnet-4.6",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "sonnet-4.6",
      "planned": 120,
      "completed": 114,
      "failed": 6,
      "completionRate": 0.95,
      "primaryScore": 0.6230333333333334,
      "attributableScore": 0.6230333333333334,
      "completedScore": 0.6616283185840709,
      "ruleAvg": 0.9144562795878586,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 6,
      "sandboxExcludedN": 0,
      "costRmb": 312.29028525,
      "costPerCompleted": 2.7393884671052633,
      "medianSec": 209.97187793254852,
      "avgSec": 272.62613009360797,
      "toolCallAvg": 8.5,
      "turnAvg": 9.219298245614034,
      "totalTokens": 0,
      "evidenceWarnings": 45,
      "rank": 6
    },
    {
      "combo": "hermes/gpt-5.5",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "gpt-5.5",
      "planned": 120,
      "completed": 119,
      "failed": 1,
      "completionRate": 0.9916666666666667,
      "primaryScore": 0.6196333333333334,
      "attributableScore": 0.6248403361344539,
      "completedScore": 0.6759636363636364,
      "ruleAvg": 0.9452614379084967,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 1,
      "costRmb": 529.250513112,
      "costPerCompleted": 4.447483303462185,
      "medianSec": 166.9674093723297,
      "avgSec": 208.81092186535105,
      "toolCallAvg": 11.521008403361344,
      "turnAvg": 11.050420168067227,
      "totalTokens": 0,
      "evidenceWarnings": 40,
      "rank": 7
    },
    {
      "combo": "openclaw/gpt-5.5",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "gpt-5.5",
      "planned": 120,
      "completed": 116,
      "failed": 4,
      "completionRate": 0.9666666666666667,
      "primaryScore": 0.6138166666666668,
      "attributableScore": 0.6138166666666668,
      "completedScore": 0.6405043478260871,
      "ruleAvg": 0.9423679529282978,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 4,
      "sandboxExcludedN": 0,
      "costRmb": 461.50215131199997,
      "costPerCompleted": 3.978466821655172,
      "medianSec": 136.7730622291565,
      "avgSec": 172.152513495807,
      "toolCallAvg": 7.931034482758621,
      "turnAvg": 7.724137931034483,
      "totalTokens": 0,
      "evidenceWarnings": 37,
      "rank": 8
    },
    {
      "combo": "openclaw/opus-4.6",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "opus-4.6",
      "planned": 120,
      "completed": 110,
      "failed": 10,
      "completionRate": 0.9166666666666666,
      "primaryScore": 0.6019583333333335,
      "attributableScore": 0.6019583333333335,
      "completedScore": 0.6627064220183487,
      "ruleAvg": 0.9441161616161616,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 10,
      "sandboxExcludedN": 0,
      "costRmb": 504.78353373,
      "costPerCompleted": 4.588941215727273,
      "medianSec": 237.79434549808502,
      "avgSec": 269.9125850092281,
      "toolCallAvg": 9.545454545454545,
      "turnAvg": 9.372727272727273,
      "totalTokens": 0,
      "evidenceWarnings": 44,
      "rank": 9
    },
    {
      "combo": "openclaw/deepseek-v4-pro",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "deepseek-v4-pro",
      "planned": 120,
      "completed": 119,
      "failed": 1,
      "completionRate": 0.9916666666666667,
      "primaryScore": 0.5882000000000002,
      "attributableScore": 0.5882000000000002,
      "completedScore": 0.5931428571428573,
      "ruleAvg": 0.9290682939842604,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 0,
      "costRmb": 39.88268902675,
      "costPerCompleted": 0.33514864728361343,
      "medianSec": 315.4509677886963,
      "avgSec": 398.533366934592,
      "toolCallAvg": 18.45378151260504,
      "turnAvg": 17.69747899159664,
      "totalTokens": 0,
      "evidenceWarnings": 54,
      "rank": 10
    },
    {
      "combo": "hermes/deepseek-v4-pro",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "deepseek-v4-pro",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.5855250000000002,
      "attributableScore": 0.5855250000000002,
      "completedScore": 0.5855250000000002,
      "ruleAvg": 0.9386937830687831,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 32.77010536225,
      "costPerCompleted": 0.27308421135208333,
      "medianSec": 343.0557482242584,
      "avgSec": 482.7272852142652,
      "toolCallAvg": 16.133333333333333,
      "turnAvg": 14.633333333333333,
      "totalTokens": 0,
      "evidenceWarnings": 82,
      "rank": 11
    },
    {
      "combo": "deepagents/opus-4.6",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "opus-4.6",
      "planned": 120,
      "completed": 108,
      "failed": 12,
      "completionRate": 0.9,
      "primaryScore": 0.5726833333333334,
      "attributableScore": 0.6247454545454546,
      "completedScore": 0.6483207547169813,
      "ruleAvg": 0.9425080834803057,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 2,
      "sandboxExcludedN": 10,
      "costRmb": 474.50267704,
      "costPerCompleted": 4.393543305925926,
      "medianSec": 283.09596049785614,
      "avgSec": 488.64075058477897,
      "toolCallAvg": 12.88888888888889,
      "turnAvg": 13.88888888888889,
      "totalTokens": 0,
      "evidenceWarnings": 36,
      "rank": 12
    },
    {
      "combo": "deepagents/deepseek-v4-pro",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "deepseek-v4-pro",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.5621416666666668,
      "attributableScore": 0.5621416666666668,
      "completedScore": 0.5668655462184875,
      "ruleAvg": 0.9459027777777779,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 28.93345157675,
      "costPerCompleted": 0.24111209647291665,
      "medianSec": 264.43418550491333,
      "avgSec": 374.4106177806854,
      "toolCallAvg": 18.058333333333334,
      "turnAvg": 18.833333333333332,
      "totalTokens": 0,
      "evidenceWarnings": 69,
      "rank": 13
    },
    {
      "combo": "hermes/kimi-k2.6",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "kimi-k2.6",
      "planned": 120,
      "completed": 105,
      "failed": 15,
      "completionRate": 0.875,
      "primaryScore": 0.5613083333333334,
      "attributableScore": 0.6354433962264152,
      "completedScore": 0.6476634615384617,
      "ruleAvg": 0.937962962962963,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 14,
      "costRmb": 74.5394989,
      "costPerCompleted": 0.7098999895238095,
      "medianSec": 462.30649971961975,
      "avgSec": 842.0059774625869,
      "toolCallAvg": 8.504761904761905,
      "turnAvg": 7.857142857142857,
      "totalTokens": 0,
      "evidenceWarnings": 36,
      "rank": 14
    },
    {
      "combo": "hermes/MiniMax-M3",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "MiniMax-M3",
      "planned": 120,
      "completed": 108,
      "failed": 12,
      "completionRate": 0.9,
      "primaryScore": 0.5246250000000001,
      "attributableScore": 0.5620982142857144,
      "completedScore": 0.5829166666666667,
      "ruleAvg": 0.9339212228101117,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 4,
      "sandboxExcludedN": 8,
      "costRmb": 72.8587515,
      "costPerCompleted": 0.6746180694444445,
      "medianSec": 476.5036574602127,
      "avgSec": 733.443874573266,
      "toolCallAvg": 12.99074074074074,
      "turnAvg": 11.777777777777779,
      "totalTokens": 0,
      "evidenceWarnings": 157,
      "rank": 15
    },
    {
      "combo": "deepagents/MiniMax-M3",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "MiniMax-M3",
      "planned": 120,
      "completed": 107,
      "failed": 13,
      "completionRate": 0.8916666666666667,
      "primaryScore": 0.5195916666666668,
      "attributableScore": 0.551778761061947,
      "completedScore": 0.5827196261682244,
      "ruleAvg": 0.939122533748702,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 6,
      "sandboxExcludedN": 7,
      "costRmb": 107.99480556,
      "costPerCompleted": 1.009297248224299,
      "medianSec": 353.4601068496704,
      "avgSec": 517.0575462991947,
      "toolCallAvg": 23.317757009345794,
      "turnAvg": 24.317757009345794,
      "totalTokens": 0,
      "evidenceWarnings": 134,
      "rank": 16
    },
    {
      "combo": "openclaw/kimi-k2.6",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "kimi-k2.6",
      "planned": 120,
      "completed": 112,
      "failed": 8,
      "completionRate": 0.9333333333333333,
      "primaryScore": 0.5192583333333335,
      "attributableScore": 0.5192583333333335,
      "completedScore": 0.5613603603603605,
      "ruleAvg": 0.8662025226757369,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 8,
      "sandboxExcludedN": 0,
      "costRmb": 108.21758410000001,
      "costPerCompleted": 0.9662284294642858,
      "medianSec": 289.7165789604187,
      "avgSec": 429.16604862042834,
      "toolCallAvg": 13.875,
      "turnAvg": 13.678571428571429,
      "totalTokens": 0,
      "evidenceWarnings": 39,
      "rank": 17
    },
    {
      "combo": "deepagents/kimi-k2.6",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "kimi-k2.6",
      "planned": 120,
      "completed": 98,
      "failed": 22,
      "completionRate": 0.8166666666666667,
      "primaryScore": 0.5148750000000001,
      "attributableScore": 0.6178500000000001,
      "completedScore": 0.636958762886598,
      "ruleAvg": 0.9264820213799805,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 2,
      "sandboxExcludedN": 20,
      "costRmb": 185.59585520000002,
      "costPerCompleted": 1.8938352571428574,
      "medianSec": 305.91182601451874,
      "avgSec": 681.2393812525029,
      "toolCallAvg": 21.142857142857142,
      "turnAvg": 22.142857142857142,
      "totalTokens": 0,
      "evidenceWarnings": 39,
      "rank": 18
    },
    {
      "combo": "claudecode/haiku-4.5",
      "harness": "claudecode",
      "harnessLabel": "Claude Code",
      "model": "haiku-4.5",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.5132833333333334,
      "attributableScore": 0.5132833333333334,
      "completedScore": 0.5356000000000002,
      "ruleAvg": 0.9306382275132276,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 119.594975,
      "costPerCompleted": 0.9966247916666667,
      "medianSec": 82.598623752594,
      "avgSec": 132.79287673036256,
      "toolCallAvg": 7.233333333333333,
      "turnAvg": 1.9916666666666667,
      "totalTokens": 0,
      "evidenceWarnings": 52,
      "rank": 19
    },
    {
      "combo": "deepagents/haiku-4.5",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "haiku-4.5",
      "planned": 120,
      "completed": 118,
      "failed": 2,
      "completionRate": 0.9833333333333333,
      "primaryScore": 0.5066750000000001,
      "attributableScore": 0.5066750000000001,
      "completedScore": 0.524146551724138,
      "ruleAvg": 0.9439097390368576,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 2,
      "sandboxExcludedN": 0,
      "costRmb": 127.4224525,
      "costPerCompleted": 1.0798512923728814,
      "medianSec": 160.13615810871124,
      "avgSec": 286.8777504128925,
      "toolCallAvg": 12.38135593220339,
      "turnAvg": 13.38135593220339,
      "totalTokens": 0,
      "evidenceWarnings": 53,
      "rank": 20
    },
    {
      "combo": "hermes/sonnet-4.6",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "sonnet-4.6",
      "planned": 120,
      "completed": 118,
      "failed": 2,
      "completionRate": 0.9833333333333333,
      "primaryScore": 0.4575083333333334,
      "attributableScore": 0.4613529411764707,
      "completedScore": 0.4652627118644069,
      "ruleAvg": 0.7949993274145816,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 1,
      "costRmb": 141.6686025,
      "costPerCompleted": 1.200581377118644,
      "medianSec": 341.5551677942276,
      "avgSec": 460.42196666790267,
      "toolCallAvg": 5.627118644067797,
      "turnAvg": 5.9576271186440675,
      "totalTokens": 0,
      "evidenceWarnings": 21,
      "rank": 21
    },
    {
      "combo": "openclaw/haiku-4.5",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "haiku-4.5",
      "planned": 120,
      "completed": 111,
      "failed": 9,
      "completionRate": 0.925,
      "primaryScore": 0.4293333333333334,
      "attributableScore": 0.43661016949152553,
      "completedScore": 0.4683636363636365,
      "ruleAvg": 0.8515980265980266,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 7,
      "sandboxExcludedN": 2,
      "costRmb": 111.32080725,
      "costPerCompleted": 1.0028901554054055,
      "medianSec": 148.3782000541687,
      "avgSec": 292.3225077508806,
      "toolCallAvg": 8.00900900900901,
      "turnAvg": 8.63963963963964,
      "totalTokens": 0,
      "evidenceWarnings": 36,
      "rank": 22
    },
    {
      "combo": "hermes/opus-4.6",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "opus-4.6",
      "planned": 120,
      "completed": 118,
      "failed": 2,
      "completionRate": 0.9833333333333333,
      "primaryScore": 0.42543333333333344,
      "attributableScore": 0.4326440677966103,
      "completedScore": 0.4439304347826088,
      "ruleAvg": 0.7920937584073177,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 378.84127561,
      "costPerCompleted": 3.2105192848305086,
      "medianSec": 272.3082025051117,
      "avgSec": 366.1287659891581,
      "toolCallAvg": 9.067796610169491,
      "turnAvg": 8.5,
      "totalTokens": 0,
      "evidenceWarnings": 22,
      "rank": 23
    },
    {
      "combo": "openclaw/MiniMax-M3",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "MiniMax-M3",
      "planned": 120,
      "completed": 92,
      "failed": 28,
      "completionRate": 0.7666666666666667,
      "primaryScore": 0.4209833333333334,
      "attributableScore": 0.44706194690265494,
      "completedScore": 0.549108695652174,
      "ruleAvg": 0.9246549344375431,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 21,
      "sandboxExcludedN": 7,
      "costRmb": 64.02446322,
      "costPerCompleted": 0.6959180784782609,
      "medianSec": 467.0343792438507,
      "avgSec": 760.5731139805006,
      "toolCallAvg": 14.66304347826087,
      "turnAvg": 13.597826086956522,
      "totalTokens": 0,
      "evidenceWarnings": 136,
      "rank": 24
    },
    {
      "combo": "hermes/haiku-4.5",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "haiku-4.5",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.40480000000000005,
      "attributableScore": 0.40480000000000005,
      "completedScore": 0.40480000000000005,
      "ruleAvg": 0.8129662698412699,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 103.2364125,
      "costPerCompleted": 0.8603034375,
      "medianSec": 145.32469582557678,
      "avgSec": 175.82761585911115,
      "toolCallAvg": 9.225,
      "turnAvg": 9.675,
      "totalTokens": 0,
      "evidenceWarnings": 28,
      "rank": 25
    },
    {
      "combo": "hermes/gpt-4.1-mini",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "gpt-4.1-mini",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.28585000000000005,
      "attributableScore": 0.28585000000000005,
      "completedScore": 0.29069491525423735,
      "ruleAvg": 0.7982969576719577,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 28.6482135,
      "costPerCompleted": 0.2387351125,
      "medianSec": 66.36361956596375,
      "avgSec": 99.47463997205098,
      "toolCallAvg": 6.558333333333334,
      "turnAvg": 6.983333333333333,
      "totalTokens": 0,
      "evidenceWarnings": 36,
      "rank": 26
    },
    {
      "combo": "hermes/qwen3-235b-a22b",
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "model": "qwen3-235b-a22b",
      "planned": 120,
      "completed": 119,
      "failed": 1,
      "completionRate": 0.9916666666666667,
      "primaryScore": 0.27025000000000005,
      "attributableScore": 0.27025000000000005,
      "completedScore": 0.27483050847457635,
      "ruleAvg": 0.8650293450713619,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 0,
      "costRmb": 25.653421780000002,
      "costPerCompleted": 0.2155749729411765,
      "medianSec": 162.2273554801941,
      "avgSec": 219.56102950432722,
      "toolCallAvg": 4.436974789915967,
      "turnAvg": 5.445378151260504,
      "totalTokens": 0,
      "evidenceWarnings": 42,
      "rank": 27
    },
    {
      "combo": "codex/gpt-4.1-mini",
      "harness": "codex",
      "harnessLabel": "Codex",
      "model": "gpt-4.1-mini",
      "planned": 120,
      "completed": 120,
      "failed": 0,
      "completionRate": 1.0,
      "primaryScore": 0.2623916666666667,
      "attributableScore": 0.2623916666666667,
      "completedScore": 0.26459663865546224,
      "ruleAvg": 0.7706646825396825,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 31.5051845,
      "costPerCompleted": 0.26254320416666665,
      "medianSec": 45.58135521411896,
      "avgSec": 60.51360693176587,
      "toolCallAvg": 6.475,
      "turnAvg": 1.9,
      "totalTokens": 0,
      "evidenceWarnings": 54,
      "rank": 28
    },
    {
      "combo": "deepagents/gpt-4.1-mini",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "gpt-4.1-mini",
      "planned": 120,
      "completed": 118,
      "failed": 2,
      "completionRate": 0.9833333333333333,
      "primaryScore": 0.26001666666666673,
      "attributableScore": 0.26442372881355936,
      "completedScore": 0.2666837606837607,
      "ruleAvg": 0.7513754371805219,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 18.820409,
      "costPerCompleted": 0.15949499152542373,
      "medianSec": 65.59104585647583,
      "avgSec": 95.95215282601825,
      "toolCallAvg": 11.330508474576272,
      "turnAvg": 12.330508474576272,
      "totalTokens": 0,
      "evidenceWarnings": 29,
      "rank": 29
    },
    {
      "combo": "openclaw/gpt-4.1-mini",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "gpt-4.1-mini",
      "planned": 120,
      "completed": 113,
      "failed": 7,
      "completionRate": 0.9416666666666667,
      "primaryScore": 0.25625000000000003,
      "attributableScore": 0.25625000000000003,
      "completedScore": 0.2745535714285715,
      "ruleAvg": 0.7426780446691952,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 7,
      "sandboxExcludedN": 0,
      "costRmb": 24.0574315,
      "costPerCompleted": 0.21289762389380532,
      "medianSec": 55.73344135284424,
      "avgSec": 66.10636717872282,
      "toolCallAvg": 3.106194690265487,
      "turnAvg": 3.743362831858407,
      "totalTokens": 0,
      "evidenceWarnings": 19,
      "rank": 30
    },
    {
      "combo": "deepagents/qwen3-235b-a22b",
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "model": "qwen3-235b-a22b",
      "planned": 120,
      "completed": 111,
      "failed": 9,
      "completionRate": 0.925,
      "primaryScore": 0.24128333333333338,
      "attributableScore": 0.2585178571428572,
      "completedScore": 0.26321818181818185,
      "ruleAvg": 0.876923351923352,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 8,
      "costRmb": 22.490760960000003,
      "costPerCompleted": 0.20261946810810813,
      "medianSec": 136.649507522583,
      "avgSec": 335.4801481478923,
      "toolCallAvg": 7.126126126126126,
      "turnAvg": 8.126126126126126,
      "totalTokens": 0,
      "evidenceWarnings": 50,
      "rank": 31
    },
    {
      "combo": "openclaw/qwen3-235b-a22b",
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "model": "qwen3-235b-a22b",
      "planned": 120,
      "completed": 97,
      "failed": 23,
      "completionRate": 0.8083333333333333,
      "primaryScore": 0.20002500000000004,
      "attributableScore": 0.20002500000000004,
      "completedScore": 0.2474536082474227,
      "ruleAvg": 0.8098019963999346,
      "visualAvg": null,
      "visualN": 0,
      "textN": 0,
      "missingN": 0,
      "attributableFail0N": 23,
      "sandboxExcludedN": 0,
      "costRmb": 21.26311334,
      "costPerCompleted": 0.21920735402061856,
      "medianSec": 120.01799988746643,
      "avgSec": 159.76701109679703,
      "toolCallAvg": 3.9690721649484537,
      "turnAvg": 4.896907216494846,
      "totalTokens": 0,
      "evidenceWarnings": 31,
      "rank": 32
    }
  ],
  "taskClasses": [
    {
      "id": "technical_system_tooling",
      "label": "Technical Tooling",
      "taskCount": 19,
      "primaryScore": 0.6225277777777779,
      "failedN": 13,
      "sandboxExcludedN": 8,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-293915333729767424_i0177",
          "subclassName": "Technical documentation and code analysis",
          "businessTask": "",
          "primaryScore": 0.5859897177419355,
          "taskCount": 5,
          "bestCombo": "openclaw/gpt-5.5",
          "bestScore": 0.8810000000000001
        },
        {
          "taskId": "fb-289338654239809536_i0002",
          "subclassName": "Skill installation and configuration",
          "businessTask": "",
          "primaryScore": 0.5879771634615386,
          "taskCount": 4,
          "bestCombo": "hermes/gpt-5.5",
          "bestScore": 0.8650000000000002
        },
        {
          "taskId": "fb-294359610536517632_i0007",
          "subclassName": "Technical Q&A",
          "businessTask": "",
          "primaryScore": 0.6429039712572375,
          "taskCount": 7,
          "bestCombo": "hermes/opus-4.6",
          "bestScore": 0.9450000000000002
        }
      ]
    },
    {
      "id": "project_operations_sales_customer",
      "label": "Project / Sales / Customer Ops",
      "taskCount": 12,
      "primaryScore": 0.5541197916666668,
      "failedN": 16,
      "sandboxExcludedN": 8,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-295028533229637632_i0030",
          "subclassName": "Project planning and execution",
          "businessTask": "",
          "primaryScore": 0.4963182529199111,
          "taskCount": 4,
          "bestCombo": "deepagents/deepseek-v4-pro",
          "bestScore": 0.7440000000000001
        },
        {
          "taskId": "fb-293915333729767424_i0162",
          "subclassName": "Reception planning and task optimization",
          "businessTask": "",
          "primaryScore": 0.6094209677419357,
          "taskCount": 5,
          "bestCombo": "deepagents/gpt-5.5",
          "bestScore": 0.8720000000000001
        }
      ]
    },
    {
      "id": "product_design_digital_delivery",
      "label": "Product & Digital Delivery",
      "taskCount": 35,
      "primaryScore": 0.47854387755102046,
      "failedN": 48,
      "sandboxExcludedN": 20,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-300554893528223744_i0001",
          "subclassName": "Product design proposal refinement",
          "businessTask": "",
          "primaryScore": 0.3781967025089606,
          "taskCount": 3,
          "bestCombo": "hermes/gpt-5.5",
          "bestScore": 0.8120000000000002
        },
        {
          "taskId": "fb-300327546568937472_i0010",
          "subclassName": "Product naming and architecture design",
          "businessTask": "",
          "primaryScore": 0.4615501881720431,
          "taskCount": 5,
          "bestCombo": "openclaw/opus-4.6",
          "bestScore": 0.5520000000000002
        },
        {
          "taskId": "fb-296127628337803264_i0042",
          "subclassName": "Digital deliverable design",
          "businessTask": "",
          "primaryScore": 0.4627539081885857,
          "taskCount": 5,
          "bestCombo": "hermes/MiniMax-M3",
          "bestScore": 0.8130000000000003
        }
      ]
    },
    {
      "id": "knowledge_document_collaboration",
      "label": "Knowledge & Document Work",
      "taskCount": 17,
      "primaryScore": 0.4641708333333334,
      "failedN": 20,
      "sandboxExcludedN": 6,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-298312955521409024_i0010",
          "subclassName": "Document writing and revision",
          "businessTask": "",
          "primaryScore": 0.5040540384615386,
          "taskCount": 5,
          "bestCombo": "hermes/opus-4.6",
          "bestScore": 0.6080000000000002
        }
      ]
    },
    {
      "id": "data_business_analysis",
      "label": "Data & Business Analysis",
      "taskCount": 21,
      "primaryScore": 0.4517546125461256,
      "failedN": 38,
      "sandboxExcludedN": 14,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-293602324708892672_i0041",
          "subclassName": "Data organization and validation",
          "businessTask": "",
          "primaryScore": 0.4065604838709678,
          "taskCount": 5,
          "bestCombo": "deepagents/deepseek-v4-pro",
          "bestScore": 0.21000000000000005
        },
        {
          "taskId": "fb-301923355471237120_i0035",
          "subclassName": "Accounting entry processing",
          "businessTask": "",
          "primaryScore": 0.4379575403225807,
          "taskCount": 5,
          "bestCombo": "deepagents/haiku-4.5",
          "bestScore": 0.6560000000000002
        },
        {
          "taskId": "fb-298312955521409024_i0001",
          "subclassName": "Financial and data analysis",
          "businessTask": "",
          "primaryScore": 0.46007620967741947,
          "taskCount": 5,
          "bestCombo": "openclaw/MiniMax-M3",
          "bestScore": 0.8900000000000001
        }
      ]
    },
    {
      "id": "research_intelligence_decision",
      "label": "Research & Decision Support",
      "taskCount": 19,
      "primaryScore": 0.43585022026431725,
      "failedN": 22,
      "sandboxExcludedN": 19,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-295445184949329920_i0079",
          "subclassName": "Product and talent analysis",
          "businessTask": "",
          "primaryScore": 0.5000806451612904,
          "taskCount": 3,
          "bestCombo": "openclaw/gpt-5.5",
          "bestScore": 0.6450000000000001
        }
      ]
    },
    {
      "id": "management_reporting_org_support",
      "label": "Management Reporting",
      "taskCount": 18,
      "primaryScore": 0.3952630434782609,
      "failedN": 43,
      "sandboxExcludedN": 16,
      "winner": "",
      "winnerScore": null,
      "hardest": [
        {
          "taskId": "fb-296965480151789568_i0011",
          "subclassName": "Presentation document creation",
          "businessTask": "",
          "primaryScore": 0.3121121863799284,
          "taskCount": 9,
          "bestCombo": "deepagents/deepseek-v4-pro",
          "bestScore": 0.22000000000000006
        }
      ]
    }
  ],
  "taskExtremes": {
    "hardest": [
      {
        "taskId": "fb-293602324708892672_i0041",
        "classId": "data_business_analysis",
        "classLabel": "Data & Business Analysis",
        "subclassName": "Data organization and validation",
        "businessTask": "",
        "primaryScore": 0.06000000000000002,
        "attributableScore": 0.12000000000000004,
        "validScore": 0.18000000000000005,
        "scoreStd": 0.06,
        "failedN": 4,
        "sandboxExcludedN": 3,
        "bestCombo": "deepagents/deepseek-v4-pro",
        "bestScore": 0.21000000000000005,
        "worstCombo": "hermes/deepseek-v4-pro",
        "worstScore": 0.15000000000000005
      },
      {
        "taskId": "fb-296965480151789568_i0011",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.0666666666666667,
        "attributableScore": 0.08000000000000003,
        "validScore": 0.08000000000000003,
        "scoreStd": 0.22000000000000006,
        "failedN": 1,
        "sandboxExcludedN": 1,
        "bestCombo": "deepagents/deepseek-v4-pro",
        "bestScore": 0.22000000000000006,
        "worstCombo": "hermes/MiniMax-M3",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-296127628337803264_i0042",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Digital deliverable design",
        "businessTask": "",
        "primaryScore": 0.15009375000000003,
        "attributableScore": 0.15009375000000003,
        "validScore": 0.15009375000000003,
        "scoreStd": 0.8130000000000003,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "hermes/MiniMax-M3",
        "bestScore": 0.8130000000000003,
        "worstCombo": "hermes/sonnet-4.6",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-305917114189914112_i0001",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.17268750000000002,
        "attributableScore": 0.19055172413793106,
        "validScore": 0.21253846153846156,
        "scoreStd": 0.7280000000000001,
        "failedN": 6,
        "sandboxExcludedN": 3,
        "bestCombo": "openclaw/deepseek-v4-pro",
        "bestScore": 0.7280000000000001,
        "worstCombo": "hermes/gpt-5.5",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-301923355471237120_i0019",
        "classId": "data_business_analysis",
        "classLabel": "Data & Business Analysis",
        "subclassName": "Data organization and validation",
        "businessTask": "",
        "primaryScore": 0.18631250000000005,
        "attributableScore": 0.18631250000000005,
        "validScore": 0.19232258064516133,
        "scoreStd": 0.4910000000000001,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "hermes/MiniMax-M3",
        "bestScore": 0.5360000000000001,
        "worstCombo": "claudecode/haiku-4.5",
        "worstScore": 0.04500000000000001
      },
      {
        "taskId": "fb-298403499081736192_i0051",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.19796875000000003,
        "attributableScore": 0.218448275862069,
        "validScore": 0.23462962962962966,
        "scoreStd": 0.5780000000000001,
        "failedN": 5,
        "sandboxExcludedN": 3,
        "bestCombo": "claudecode/haiku-4.5",
        "bestScore": 0.5880000000000001,
        "worstCombo": "codex/gpt-5.5",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-298403499081736192_i0043",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Slide optimization and conversion",
        "businessTask": "",
        "primaryScore": 0.2044615384615385,
        "attributableScore": 0.23113043478260872,
        "validScore": 0.2797894736842106,
        "scoreStd": 0.674,
        "failedN": 7,
        "sandboxExcludedN": 3,
        "bestCombo": "deepagents/gpt-5.5",
        "bestScore": 0.674,
        "worstCombo": "deepagents/gpt-4.1-mini",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-300327546568937472_i0010",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Product naming and architecture design",
        "businessTask": "",
        "primaryScore": 0.21311538461538465,
        "attributableScore": 0.23087500000000005,
        "validScore": 0.24091304347826092,
        "scoreStd": 0.5520000000000002,
        "failedN": 3,
        "sandboxExcludedN": 2,
        "bestCombo": "openclaw/opus-4.6",
        "bestScore": 0.5520000000000002,
        "worstCombo": "claudecode/opus-4.6",
        "worstScore": 0.025000000000000005
      },
      {
        "taskId": "fb-296450218512093184_i0024",
        "classId": "knowledge_document_collaboration",
        "classLabel": "Knowledge & Document Work",
        "subclassName": "Weekly report and OKR documentation",
        "businessTask": "",
        "primaryScore": 0.22516666666666674,
        "attributableScore": 0.22516666666666674,
        "validScore": 0.22516666666666674,
        "scoreStd": 0.8160000000000002,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "openclaw/deepseek-v4-pro",
        "bestScore": 0.8360000000000002,
        "worstCombo": "openclaw/MiniMax-M3",
        "worstScore": 0.020000000000000007
      },
      {
        "taskId": "fb-293915333729767424_i0097",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.23062500000000005,
        "attributableScore": 0.23806451612903232,
        "validScore": 0.2733333333333334,
        "scoreStd": 0.6080000000000001,
        "failedN": 5,
        "sandboxExcludedN": 1,
        "bestCombo": "openclaw/haiku-4.5",
        "bestScore": 0.6080000000000001,
        "worstCombo": "deepagents/MiniMax-M3",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-300327546568937472_i0008",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Product naming and architecture design",
        "businessTask": "",
        "primaryScore": 0.23996875000000004,
        "attributableScore": 0.25596666666666673,
        "validScore": 0.28440740740740744,
        "scoreStd": 0.66,
        "failedN": 5,
        "sandboxExcludedN": 2,
        "bestCombo": "openclaw/gpt-4.1-mini",
        "bestScore": 0.66,
        "worstCombo": "hermes/opus-4.6",
        "worstScore": 0.005000000000000002
      },
      {
        "taskId": "fb-295193743580024832_i0010",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Frontend page generation",
        "businessTask": "",
        "primaryScore": 0.24681250000000005,
        "attributableScore": 0.24681250000000005,
        "validScore": 0.34339130434782617,
        "scoreStd": 0.8160000000000002,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "claudecode/sonnet-4.6",
        "bestScore": 0.8160000000000002,
        "worstCombo": "deepagents/haiku-4.5",
        "worstScore": 0.010000000000000004
      }
    ],
    "highestVariance": [
      {
        "taskId": "fb-300894236985872384_i0003",
        "classId": "data_business_analysis",
        "classLabel": "Data & Business Analysis",
        "subclassName": "Financial and data analysis",
        "businessTask": "",
        "primaryScore": 0.4706875000000001,
        "attributableScore": 0.4706875000000001,
        "validScore": 0.5193793103448276,
        "scoreStd": 0.963,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "deepagents/sonnet-4.6",
        "bestScore": 0.963,
        "worstCombo": "codex/gpt-4.1-mini",
        "worstScore": 0.03000000000000001
      },
      {
        "taskId": "fb-294793101531254784_i0003",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Digital deliverable design",
        "businessTask": "",
        "primaryScore": 0.5433461538461539,
        "attributableScore": 0.5433461538461539,
        "validScore": 0.7063500000000001,
        "scoreStd": 0.9550000000000002,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "openclaw/opus-4.6",
        "bestScore": 0.9550000000000002,
        "worstCombo": "openclaw/qwen3-235b-a22b",
        "worstScore": 0.15800000000000006
      },
      {
        "taskId": "fb-302441929931546624_i0005",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Digital deliverable design",
        "businessTask": "",
        "primaryScore": 0.6074062500000001,
        "attributableScore": 0.6074062500000001,
        "validScore": 0.6270000000000001,
        "scoreStd": 0.9550000000000001,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "hermes/kimi-k2.6",
        "bestScore": 0.9550000000000001,
        "worstCombo": "deepagents/qwen3-235b-a22b",
        "worstScore": 0.06300000000000001
      },
      {
        "taskId": "fb-293722907366957056_i0018",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Product naming and architecture design",
        "businessTask": "",
        "primaryScore": 0.6538750000000001,
        "attributableScore": 0.6538750000000001,
        "validScore": 0.6749677419354839,
        "scoreStd": 0.9530000000000002,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "deepagents/MiniMax-M3",
        "bestScore": 0.9530000000000002,
        "worstCombo": "openclaw/MiniMax-M3",
        "worstScore": 0.2
      },
      {
        "taskId": "fb-293915333729767424_i0100",
        "classId": "project_operations_sales_customer",
        "classLabel": "Project / Sales / Customer Ops",
        "subclassName": "Reception planning and task optimization",
        "businessTask": "",
        "primaryScore": 0.6844375000000001,
        "attributableScore": 0.6844375000000001,
        "validScore": 0.6844375000000001,
        "scoreStd": 0.9470000000000002,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "claudecode/sonnet-4.6",
        "bestScore": 0.9470000000000002,
        "worstCombo": "hermes/gpt-4.1-mini",
        "worstScore": 0.020000000000000007
      },
      {
        "taskId": "fb-294359610536517632_i0007",
        "classId": "technical_system_tooling",
        "classLabel": "Technical Tooling",
        "subclassName": "Technical Q&A",
        "businessTask": "",
        "primaryScore": 0.5326538461538463,
        "attributableScore": 0.5539600000000001,
        "validScore": 0.6295000000000001,
        "scoreStd": 0.9450000000000002,
        "failedN": 1,
        "sandboxExcludedN": 1,
        "bestCombo": "hermes/opus-4.6",
        "bestScore": 0.9450000000000002,
        "worstCombo": "openclaw/haiku-4.5",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-297293965693100032_i0009",
        "classId": "knowledge_document_collaboration",
        "classLabel": "Knowledge & Document Work",
        "subclassName": "Skill documentation management",
        "businessTask": "",
        "primaryScore": 0.4989375000000001,
        "attributableScore": 0.5322000000000001,
        "validScore": 0.5913333333333335,
        "scoreStd": 0.9440000000000001,
        "failedN": 5,
        "sandboxExcludedN": 2,
        "bestCombo": "deepagents/gpt-5.5",
        "bestScore": 0.9440000000000001,
        "worstCombo": "openclaw/sonnet-4.6",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-295473273280442368_i0004",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Project initiation and documentation",
        "businessTask": "",
        "primaryScore": 0.5626153846153847,
        "attributableScore": 0.5626153846153847,
        "validScore": 0.5626153846153847,
        "scoreStd": 0.9420000000000002,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "deepagents/gpt-5.5",
        "bestScore": 0.9420000000000002,
        "worstCombo": "codex/gpt-4.1-mini",
        "worstScore": 0.07600000000000003
      },
      {
        "taskId": "fb-293722907937382400_i0049",
        "classId": "technical_system_tooling",
        "classLabel": "Technical Tooling",
        "subclassName": "System prompt generation",
        "businessTask": "",
        "primaryScore": 0.7428461538461539,
        "attributableScore": 0.7428461538461539,
        "validScore": 0.7428461538461539,
        "scoreStd": 0.9310000000000002,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "deepagents/opus-4.6",
        "bestScore": 0.9310000000000002,
        "worstCombo": "deepagents/gpt-4.1-mini",
        "worstScore": 0.026000000000000006
      },
      {
        "taskId": "fb-292138297013084160_i0043",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Interview evaluation generation",
        "businessTask": "",
        "primaryScore": 0.6875937500000001,
        "attributableScore": 0.6875937500000001,
        "validScore": 0.7587241379310347,
        "scoreStd": 0.9290000000000002,
        "failedN": 3,
        "sandboxExcludedN": 0,
        "bestCombo": "openclaw/kimi-k2.6",
        "bestScore": 0.9290000000000002,
        "worstCombo": "hermes/gpt-4.1-mini",
        "worstScore": 0.040000000000000015
      },
      {
        "taskId": "fb-296965480151789568_i0023",
        "classId": "data_business_analysis",
        "classLabel": "Data & Business Analysis",
        "subclassName": "Data organization and validation",
        "businessTask": "",
        "primaryScore": 0.6260625000000001,
        "attributableScore": 0.6260625000000001,
        "validScore": 0.6462580645161291,
        "scoreStd": 0.9250000000000002,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "hermes/gpt-5.5",
        "bestScore": 0.9250000000000002,
        "worstCombo": "openclaw/qwen3-235b-a22b",
        "worstScore": 0.020000000000000007
      },
      {
        "taskId": "fb-293722907937382400_i0036",
        "classId": "technical_system_tooling",
        "classLabel": "Technical Tooling",
        "subclassName": "Technical Q&A",
        "businessTask": "",
        "primaryScore": 0.6562187500000001,
        "attributableScore": 0.6999666666666667,
        "validScore": 0.6999666666666667,
        "scoreStd": 0.9240000000000002,
        "failedN": 2,
        "sandboxExcludedN": 2,
        "bestCombo": "hermes/MiniMax-M3",
        "bestScore": 0.9240000000000002,
        "worstCombo": "openclaw/qwen3-235b-a22b",
        "worstScore": 0.16000000000000006
      }
    ]
  },
  "cases": [
    {
      "key": "event-page",
      "title": "Executive Event Page",
      "taskId": "fb-293915333729767424_i0101",
      "model": "Claude Code / Sonnet 4.6",
      "artifact": "event-preview HTML",
      "lesson": "Strong frontend delivery on an event communication task, with a complete rendered page rather than a text-only response.",
      "image": "assets/cases/fb-293915333729767424_i0101__claudecode__sonnet-4.6__event-preview_html_playwright_fullpage.png"
    },
    {
      "key": "study-tour",
      "title": "AI Executive Study Tour",
      "taskId": "fb-293915333729767424_i0101",
      "model": "OpenClaw / Kimi K2.6",
      "artifact": "study-tour HTML",
      "lesson": "A cross-harness example showing how presentation structure and visual completeness vary for the same enterprise workflow.",
      "image": "assets/cases/fb-293915333729767424_i0101__openclaw__kimi-k2.6__ai_executive_study_tour_preview_html_playwright_fullpage.png"
    },
    {
      "key": "skill-standards",
      "title": "Skill Creation Standards",
      "taskId": "fb-297293965693100032_i0009",
      "model": "Codex / GPT-5.5",
      "artifact": "PDF summary pages",
      "lesson": "Document synthesis cases require faithful extraction, clean structure and publishable formatting.",
      "image": "assets/cases/fb-297293965693100032_i0009__codex__gpt-5.5__skill_creation_standards_summary_page-1.png"
    }
  ],
  "derivedBoards": {
    "efficiency": [
      {
        "harness": "deepagents",
        "primaryScore": 0.5621416666666668,
        "rank": 13,
        "evidenceWarnings": 69,
        "avgSec": 374.4106177806854,
        "scorePerMinute": 0.0900842508151219,
        "medianSec": 264.43418550491333,
        "scorePerRmb": 0.019428780046359416,
        "harnessLabel": "DeepAgents",
        "model": "deepseek-v4-pro",
        "costPerCompleted": 0.24111209647291665,
        "costRmb": 28.93345157675,
        "completionRate": 1.0,
        "reliabilityIndex": 0.8965,
        "combo": "deepagents/deepseek-v4-pro"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.5855250000000002,
        "rank": 11,
        "evidenceWarnings": 82,
        "avgSec": 482.7272852142652,
        "scorePerMinute": 0.07277711676149902,
        "medianSec": 343.0557482242584,
        "scorePerRmb": 0.0178676569247319,
        "harnessLabel": "Hermes",
        "model": "deepseek-v4-pro",
        "costPerCompleted": 0.27308421135208333,
        "costRmb": 32.77010536225,
        "completionRate": 1.0,
        "reliabilityIndex": 0.877,
        "combo": "hermes/deepseek-v4-pro"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.5882000000000002,
        "rank": 10,
        "evidenceWarnings": 54,
        "avgSec": 398.533366934592,
        "scorePerMinute": 0.08855469310250301,
        "medianSec": 315.4509677886963,
        "scorePerRmb": 0.01474825329870522,
        "harnessLabel": "OpenClaw",
        "model": "deepseek-v4-pro",
        "costPerCompleted": 0.33514864728361343,
        "costRmb": 39.88268902675,
        "completionRate": 0.9916666666666667,
        "reliabilityIndex": 0.9066666666666667,
        "combo": "openclaw/deepseek-v4-pro"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.26001666666666673,
        "rank": 29,
        "evidenceWarnings": 29,
        "avgSec": 95.95215282601825,
        "scorePerMinute": 0.16259145355798268,
        "medianSec": 65.59104585647583,
        "scorePerRmb": 0.0138156756671264,
        "harnessLabel": "DeepAgents",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.15949499152542373,
        "costRmb": 18.820409,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9318333333333333,
        "combo": "deepagents/gpt-4.1-mini"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.24128333333333338,
        "rank": 31,
        "evidenceWarnings": 50,
        "avgSec": 335.4801481478923,
        "scorePerMinute": 0.04315307501777421,
        "medianSec": 136.649507522583,
        "scorePerRmb": 0.01072810892270198,
        "harnessLabel": "DeepAgents",
        "model": "qwen3-235b-a22b",
        "costPerCompleted": 0.20261946810810813,
        "costRmb": 22.490760960000003,
        "completionRate": 0.925,
        "reliabilityIndex": 0.8140000000000001,
        "combo": "deepagents/qwen3-235b-a22b"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.25625000000000003,
        "rank": 30,
        "evidenceWarnings": 19,
        "avgSec": 66.10636717872282,
        "scorePerMinute": 0.23257971442346392,
        "medianSec": 55.73344135284424,
        "scorePerRmb": 0.010651594290105327,
        "harnessLabel": "OpenClaw",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.21289762389380532,
        "costRmb": 24.0574315,
        "completionRate": 0.9416666666666667,
        "reliabilityIndex": 0.8851666666666667,
        "combo": "openclaw/gpt-4.1-mini"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.27025000000000005,
        "rank": 27,
        "evidenceWarnings": 42,
        "avgSec": 219.56102950432722,
        "scorePerMinute": 0.07385190366708692,
        "medianSec": 162.2273554801941,
        "scorePerRmb": 0.0105346570261708,
        "harnessLabel": "Hermes",
        "model": "qwen3-235b-a22b",
        "costPerCompleted": 0.2155749729411765,
        "costRmb": 25.653421780000002,
        "completionRate": 0.9916666666666667,
        "reliabilityIndex": 0.9246666666666667,
        "combo": "hermes/qwen3-235b-a22b"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.28585000000000005,
        "rank": 26,
        "evidenceWarnings": 36,
        "avgSec": 99.47463997205098,
        "scorePerMinute": 0.1724158037145835,
        "medianSec": 66.36361956596375,
        "scorePerRmb": 0.009977934575222292,
        "harnessLabel": "Hermes",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.2387351125,
        "costRmb": 28.6482135,
        "completionRate": 1.0,
        "reliabilityIndex": 0.946,
        "combo": "hermes/gpt-4.1-mini"
      }
    ],
    "speed": [
      {
        "harness": "codex",
        "primaryScore": 0.6632416666666667,
        "rank": 1,
        "evidenceWarnings": 50,
        "avgSec": 138.93895245393117,
        "scorePerMinute": 0.28641715873879864,
        "medianSec": 117.24368071556091,
        "scorePerRmb": 0.0017286095421436844,
        "harnessLabel": "Codex",
        "model": "gpt-5.5",
        "costPerCompleted": 3.1973755519333333,
        "costRmb": 383.685066232,
        "completionRate": 1.0,
        "reliabilityIndex": 0.925,
        "combo": "codex/gpt-5.5"
      },
      {
        "harness": "codex",
        "primaryScore": 0.2623916666666667,
        "rank": 28,
        "evidenceWarnings": 54,
        "avgSec": 60.51360693176587,
        "scorePerMinute": 0.2601646273994559,
        "medianSec": 45.58135521411896,
        "scorePerRmb": 0.008328523410699807,
        "harnessLabel": "Codex",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.26254320416666665,
        "costRmb": 31.5051845,
        "completionRate": 1.0,
        "reliabilityIndex": 0.919,
        "combo": "codex/gpt-4.1-mini"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.25625000000000003,
        "rank": 30,
        "evidenceWarnings": 19,
        "avgSec": 66.10636717872282,
        "scorePerMinute": 0.23257971442346392,
        "medianSec": 55.73344135284424,
        "scorePerRmb": 0.010651594290105327,
        "harnessLabel": "OpenClaw",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.21289762389380532,
        "costRmb": 24.0574315,
        "completionRate": 0.9416666666666667,
        "reliabilityIndex": 0.8851666666666667,
        "combo": "openclaw/gpt-4.1-mini"
      },
      {
        "harness": "claudecode",
        "primaryScore": 0.5132833333333334,
        "rank": 19,
        "evidenceWarnings": 52,
        "avgSec": 132.79287673036256,
        "scorePerMinute": 0.2319175603261737,
        "medianSec": 82.598623752594,
        "scorePerRmb": 0.004291846988833213,
        "harnessLabel": "Claude Code",
        "model": "haiku-4.5",
        "costPerCompleted": 0.9966247916666667,
        "costRmb": 119.594975,
        "completionRate": 1.0,
        "reliabilityIndex": 0.922,
        "combo": "claudecode/haiku-4.5"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.6138166666666668,
        "rank": 8,
        "evidenceWarnings": 37,
        "avgSec": 172.152513495807,
        "scorePerMinute": 0.2139323978031667,
        "medianSec": 136.7730622291565,
        "scorePerRmb": 0.0013300407482861203,
        "harnessLabel": "OpenClaw",
        "model": "gpt-5.5",
        "costPerCompleted": 3.978466821655172,
        "costRmb": 461.50215131199997,
        "completionRate": 0.9666666666666667,
        "reliabilityIndex": 0.8951666666666667,
        "combo": "openclaw/gpt-5.5"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.6289000000000001,
        "rank": 5,
        "evidenceWarnings": 48,
        "avgSec": 201.34946311328372,
        "scorePerMinute": 0.18740551584570161,
        "medianSec": 137.54000389575958,
        "scorePerRmb": 0.0013363195062906005,
        "harnessLabel": "DeepAgents",
        "model": "gpt-5.5",
        "costPerCompleted": 3.9883134174576274,
        "costRmb": 470.62098326,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9033333333333333,
        "combo": "deepagents/gpt-5.5"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.6196333333333334,
        "rank": 7,
        "evidenceWarnings": 40,
        "avgSec": 208.81092186535105,
        "scorePerMinute": 0.17804624235112443,
        "medianSec": 166.9674093723297,
        "scorePerRmb": 0.0011707751206321581,
        "harnessLabel": "Hermes",
        "model": "gpt-5.5",
        "costPerCompleted": 4.447483303462185,
        "costRmb": 529.250513112,
        "completionRate": 0.9916666666666667,
        "reliabilityIndex": 0.9276666666666666,
        "combo": "hermes/gpt-5.5"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.28585000000000005,
        "rank": 26,
        "evidenceWarnings": 36,
        "avgSec": 99.47463997205098,
        "scorePerMinute": 0.1724158037145835,
        "medianSec": 66.36361956596375,
        "scorePerRmb": 0.009977934575222292,
        "harnessLabel": "Hermes",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.2387351125,
        "costRmb": 28.6482135,
        "completionRate": 1.0,
        "reliabilityIndex": 0.946,
        "combo": "hermes/gpt-4.1-mini"
      }
    ],
    "reliability": [
      {
        "harness": "hermes",
        "primaryScore": 0.40480000000000005,
        "rank": 25,
        "evidenceWarnings": 28,
        "avgSec": 175.82761585911115,
        "scorePerMinute": 0.1381352973554605,
        "medianSec": 145.32469582557678,
        "scorePerRmb": 0.00392109712258744,
        "harnessLabel": "Hermes",
        "model": "haiku-4.5",
        "costPerCompleted": 0.8603034375,
        "costRmb": 103.2364125,
        "completionRate": 1.0,
        "reliabilityIndex": 0.958,
        "combo": "hermes/haiku-4.5"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.28585000000000005,
        "rank": 26,
        "evidenceWarnings": 36,
        "avgSec": 99.47463997205098,
        "scorePerMinute": 0.1724158037145835,
        "medianSec": 66.36361956596375,
        "scorePerRmb": 0.009977934575222292,
        "harnessLabel": "Hermes",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.2387351125,
        "costRmb": 28.6482135,
        "completionRate": 1.0,
        "reliabilityIndex": 0.946,
        "combo": "hermes/gpt-4.1-mini"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.4575083333333334,
        "rank": 21,
        "evidenceWarnings": 21,
        "avgSec": 460.42196666790267,
        "scorePerMinute": 0.059620309166959776,
        "medianSec": 341.5551677942276,
        "scorePerRmb": 0.003229426459072563,
        "harnessLabel": "Hermes",
        "model": "sonnet-4.6",
        "costPerCompleted": 1.200581377118644,
        "costRmb": 141.6686025,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9438333333333333,
        "combo": "hermes/sonnet-4.6"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.42543333333333344,
        "rank": 23,
        "evidenceWarnings": 22,
        "avgSec": 366.1287659891581,
        "scorePerMinute": 0.06971864101155026,
        "medianSec": 272.3082025051117,
        "scorePerRmb": 0.0011229856953900077,
        "harnessLabel": "Hermes",
        "model": "opus-4.6",
        "costPerCompleted": 3.2105192848305086,
        "costRmb": 378.84127561,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9423333333333332,
        "combo": "hermes/opus-4.6"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.26001666666666673,
        "rank": 29,
        "evidenceWarnings": 29,
        "avgSec": 95.95215282601825,
        "scorePerMinute": 0.16259145355798268,
        "medianSec": 65.59104585647583,
        "scorePerRmb": 0.0138156756671264,
        "harnessLabel": "DeepAgents",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.15949499152542373,
        "costRmb": 18.820409,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9318333333333333,
        "combo": "deepagents/gpt-4.1-mini"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.6196333333333334,
        "rank": 7,
        "evidenceWarnings": 40,
        "avgSec": 208.81092186535105,
        "scorePerMinute": 0.17804624235112443,
        "medianSec": 166.9674093723297,
        "scorePerRmb": 0.0011707751206321581,
        "harnessLabel": "Hermes",
        "model": "gpt-5.5",
        "costPerCompleted": 4.447483303462185,
        "costRmb": 529.250513112,
        "completionRate": 0.9916666666666667,
        "reliabilityIndex": 0.9276666666666666,
        "combo": "hermes/gpt-5.5"
      },
      {
        "harness": "codex",
        "primaryScore": 0.6632416666666667,
        "rank": 1,
        "evidenceWarnings": 50,
        "avgSec": 138.93895245393117,
        "scorePerMinute": 0.28641715873879864,
        "medianSec": 117.24368071556091,
        "scorePerRmb": 0.0017286095421436844,
        "harnessLabel": "Codex",
        "model": "gpt-5.5",
        "costPerCompleted": 3.1973755519333333,
        "costRmb": 383.685066232,
        "completionRate": 1.0,
        "reliabilityIndex": 0.925,
        "combo": "codex/gpt-5.5"
      },
      {
        "harness": "claudecode",
        "primaryScore": 0.6351333333333334,
        "rank": 3,
        "evidenceWarnings": 50,
        "avgSec": 288.74613988995554,
        "scorePerMinute": 0.13197752189699713,
        "medianSec": 214.86611449718475,
        "scorePerRmb": 0.0008932436683746635,
        "harnessLabel": "Claude Code",
        "model": "opus-4.6",
        "costPerCompleted": 5.925345978,
        "costRmb": 711.0415173600001,
        "completionRate": 1.0,
        "reliabilityIndex": 0.925,
        "combo": "claudecode/opus-4.6"
      }
    ],
    "lowCost": [
      {
        "harness": "deepagents",
        "primaryScore": 0.26001666666666673,
        "rank": 29,
        "evidenceWarnings": 29,
        "avgSec": 95.95215282601825,
        "scorePerMinute": 0.16259145355798268,
        "medianSec": 65.59104585647583,
        "scorePerRmb": 0.0138156756671264,
        "harnessLabel": "DeepAgents",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.15949499152542373,
        "costRmb": 18.820409,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9318333333333333,
        "combo": "deepagents/gpt-4.1-mini"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.24128333333333338,
        "rank": 31,
        "evidenceWarnings": 50,
        "avgSec": 335.4801481478923,
        "scorePerMinute": 0.04315307501777421,
        "medianSec": 136.649507522583,
        "scorePerRmb": 0.01072810892270198,
        "harnessLabel": "DeepAgents",
        "model": "qwen3-235b-a22b",
        "costPerCompleted": 0.20261946810810813,
        "costRmb": 22.490760960000003,
        "completionRate": 0.925,
        "reliabilityIndex": 0.8140000000000001,
        "combo": "deepagents/qwen3-235b-a22b"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.25625000000000003,
        "rank": 30,
        "evidenceWarnings": 19,
        "avgSec": 66.10636717872282,
        "scorePerMinute": 0.23257971442346392,
        "medianSec": 55.73344135284424,
        "scorePerRmb": 0.010651594290105327,
        "harnessLabel": "OpenClaw",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.21289762389380532,
        "costRmb": 24.0574315,
        "completionRate": 0.9416666666666667,
        "reliabilityIndex": 0.8851666666666667,
        "combo": "openclaw/gpt-4.1-mini"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.27025000000000005,
        "rank": 27,
        "evidenceWarnings": 42,
        "avgSec": 219.56102950432722,
        "scorePerMinute": 0.07385190366708692,
        "medianSec": 162.2273554801941,
        "scorePerRmb": 0.0105346570261708,
        "harnessLabel": "Hermes",
        "model": "qwen3-235b-a22b",
        "costPerCompleted": 0.2155749729411765,
        "costRmb": 25.653421780000002,
        "completionRate": 0.9916666666666667,
        "reliabilityIndex": 0.9246666666666667,
        "combo": "hermes/qwen3-235b-a22b"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.20002500000000004,
        "rank": 32,
        "evidenceWarnings": 31,
        "avgSec": 159.76701109679703,
        "scorePerMinute": 0.0751187614865545,
        "medianSec": 120.01799988746643,
        "scorePerRmb": 0.009407136048309285,
        "harnessLabel": "OpenClaw",
        "model": "qwen3-235b-a22b",
        "costPerCompleted": 0.21920735402061856,
        "costRmb": 21.26311334,
        "completionRate": 0.8083333333333333,
        "reliabilityIndex": 0.6698333333333334,
        "combo": "openclaw/qwen3-235b-a22b"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.28585000000000005,
        "rank": 26,
        "evidenceWarnings": 36,
        "avgSec": 99.47463997205098,
        "scorePerMinute": 0.1724158037145835,
        "medianSec": 66.36361956596375,
        "scorePerRmb": 0.009977934575222292,
        "harnessLabel": "Hermes",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.2387351125,
        "costRmb": 28.6482135,
        "completionRate": 1.0,
        "reliabilityIndex": 0.946,
        "combo": "hermes/gpt-4.1-mini"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.5621416666666668,
        "rank": 13,
        "evidenceWarnings": 69,
        "avgSec": 374.4106177806854,
        "scorePerMinute": 0.0900842508151219,
        "medianSec": 264.43418550491333,
        "scorePerRmb": 0.019428780046359416,
        "harnessLabel": "DeepAgents",
        "model": "deepseek-v4-pro",
        "costPerCompleted": 0.24111209647291665,
        "costRmb": 28.93345157675,
        "completionRate": 1.0,
        "reliabilityIndex": 0.8965,
        "combo": "deepagents/deepseek-v4-pro"
      },
      {
        "harness": "codex",
        "primaryScore": 0.2623916666666667,
        "rank": 28,
        "evidenceWarnings": 54,
        "avgSec": 60.51360693176587,
        "scorePerMinute": 0.2601646273994559,
        "medianSec": 45.58135521411896,
        "scorePerRmb": 0.008328523410699807,
        "harnessLabel": "Codex",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.26254320416666665,
        "costRmb": 31.5051845,
        "completionRate": 1.0,
        "reliabilityIndex": 0.919,
        "combo": "codex/gpt-4.1-mini"
      }
    ],
    "lowWarning": [
      {
        "harness": "openclaw",
        "primaryScore": 0.25625000000000003,
        "rank": 30,
        "evidenceWarnings": 19,
        "avgSec": 66.10636717872282,
        "scorePerMinute": 0.23257971442346392,
        "medianSec": 55.73344135284424,
        "scorePerRmb": 0.010651594290105327,
        "harnessLabel": "OpenClaw",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.21289762389380532,
        "costRmb": 24.0574315,
        "completionRate": 0.9416666666666667,
        "reliabilityIndex": 0.8851666666666667,
        "combo": "openclaw/gpt-4.1-mini"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.4575083333333334,
        "rank": 21,
        "evidenceWarnings": 21,
        "avgSec": 460.42196666790267,
        "scorePerMinute": 0.059620309166959776,
        "medianSec": 341.5551677942276,
        "scorePerRmb": 0.003229426459072563,
        "harnessLabel": "Hermes",
        "model": "sonnet-4.6",
        "costPerCompleted": 1.200581377118644,
        "costRmb": 141.6686025,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9438333333333333,
        "combo": "hermes/sonnet-4.6"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.42543333333333344,
        "rank": 23,
        "evidenceWarnings": 22,
        "avgSec": 366.1287659891581,
        "scorePerMinute": 0.06971864101155026,
        "medianSec": 272.3082025051117,
        "scorePerRmb": 0.0011229856953900077,
        "harnessLabel": "Hermes",
        "model": "opus-4.6",
        "costPerCompleted": 3.2105192848305086,
        "costRmb": 378.84127561,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9423333333333332,
        "combo": "hermes/opus-4.6"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.40480000000000005,
        "rank": 25,
        "evidenceWarnings": 28,
        "avgSec": 175.82761585911115,
        "scorePerMinute": 0.1381352973554605,
        "medianSec": 145.32469582557678,
        "scorePerRmb": 0.00392109712258744,
        "harnessLabel": "Hermes",
        "model": "haiku-4.5",
        "costPerCompleted": 0.8603034375,
        "costRmb": 103.2364125,
        "completionRate": 1.0,
        "reliabilityIndex": 0.958,
        "combo": "hermes/haiku-4.5"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.26001666666666673,
        "rank": 29,
        "evidenceWarnings": 29,
        "avgSec": 95.95215282601825,
        "scorePerMinute": 0.16259145355798268,
        "medianSec": 65.59104585647583,
        "scorePerRmb": 0.0138156756671264,
        "harnessLabel": "DeepAgents",
        "model": "gpt-4.1-mini",
        "costPerCompleted": 0.15949499152542373,
        "costRmb": 18.820409,
        "completionRate": 0.9833333333333333,
        "reliabilityIndex": 0.9318333333333333,
        "combo": "deepagents/gpt-4.1-mini"
      },
      {
        "harness": "openclaw",
        "primaryScore": 0.20002500000000004,
        "rank": 32,
        "evidenceWarnings": 31,
        "avgSec": 159.76701109679703,
        "scorePerMinute": 0.0751187614865545,
        "medianSec": 120.01799988746643,
        "scorePerRmb": 0.009407136048309285,
        "harnessLabel": "OpenClaw",
        "model": "qwen3-235b-a22b",
        "costPerCompleted": 0.21920735402061856,
        "costRmb": 21.26311334,
        "completionRate": 0.8083333333333333,
        "reliabilityIndex": 0.6698333333333334,
        "combo": "openclaw/qwen3-235b-a22b"
      },
      {
        "harness": "deepagents",
        "primaryScore": 0.5726833333333334,
        "rank": 12,
        "evidenceWarnings": 36,
        "avgSec": 488.64075058477897,
        "scorePerMinute": 0.0703195547217022,
        "medianSec": 283.09596049785614,
        "scorePerRmb": 0.0012069127552784217,
        "harnessLabel": "DeepAgents",
        "model": "opus-4.6",
        "costPerCompleted": 4.393543305925926,
        "costRmb": 474.50267704,
        "completionRate": 0.9,
        "reliabilityIndex": 0.7979999999999999,
        "combo": "deepagents/opus-4.6"
      },
      {
        "harness": "hermes",
        "primaryScore": 0.5613083333333334,
        "rank": 14,
        "evidenceWarnings": 36,
        "avgSec": 842.0059774625869,
        "scorePerMinute": 0.03999793457701012,
        "medianSec": 462.30649971961975,
        "scorePerRmb": 0.00753034755554727,
        "harnessLabel": "Hermes",
        "model": "kimi-k2.6",
        "costPerCompleted": 0.7098999895238095,
        "costRmb": 74.5394989,
        "completionRate": 0.875,
        "reliabilityIndex": 0.7609999999999999,
        "combo": "hermes/kimi-k2.6"
      }
    ]
  },
  "scoreDistribution": [
    {
      "label": "<0.30",
      "count": 7,
      "combos": [
        "hermes/gpt-4.1-mini",
        "hermes/qwen3-235b-a22b",
        "codex/gpt-4.1-mini",
        "deepagents/gpt-4.1-mini",
        "openclaw/gpt-4.1-mini",
        "deepagents/qwen3-235b-a22b",
        "openclaw/qwen3-235b-a22b"
      ],
      "avgCostRmb": 24.63407636857143
    },
    {
      "label": "0.30-0.45",
      "count": 4,
      "combos": [
        "openclaw/haiku-4.5",
        "hermes/opus-4.6",
        "openclaw/MiniMax-M3",
        "hermes/haiku-4.5"
      ],
      "avgCostRmb": 164.355739645
    },
    {
      "label": "0.45-0.55",
      "count": 7,
      "combos": [
        "hermes/MiniMax-M3",
        "deepagents/MiniMax-M3",
        "openclaw/kimi-k2.6",
        "deepagents/kimi-k2.6",
        "claudecode/haiku-4.5",
        "deepagents/haiku-4.5",
        "hermes/sonnet-4.6"
      ],
      "avgCostRmb": 123.33614662285716
    },
    {
      "label": "0.55-0.62",
      "count": 8,
      "combos": [
        "hermes/gpt-5.5",
        "openclaw/gpt-5.5",
        "openclaw/opus-4.6",
        "openclaw/deepseek-v4-pro",
        "hermes/deepseek-v4-pro",
        "deepagents/opus-4.6",
        "deepagents/deepseek-v4-pro",
        "hermes/kimi-k2.6"
      ],
      "avgCostRmb": 268.2705775074688
    },
    {
      "label": ">=0.62",
      "count": 6,
      "combos": [
        "codex/gpt-5.5",
        "claudecode/sonnet-4.6",
        "claudecode/opus-4.6",
        "deepagents/sonnet-4.6",
        "deepagents/gpt-5.5",
        "openclaw/sonnet-4.6"
      ],
      "avgCostRmb": 419.172443267
    }
  ],
  "harnessMetrics": [
    {
      "harness": "claudecode",
      "harnessLabel": "Claude Code",
      "comboCount": 3,
      "primaryScore": 0.5975027777777778,
      "completionRate": 0.9944444444444445,
      "costPerCompleted": 3.228886005143126,
      "medianSec": 153.0773610273997,
      "warnings": 51.0
    },
    {
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "comboCount": 9,
      "primaryScore": 0.49310925925925936,
      "completionRate": 0.9361111111111112,
      "costPerCompleted": 1.7468586944218236,
      "medianSec": 214.14460616641574,
      "warnings": 55.22222222222222
    },
    {
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "comboCount": 9,
      "primaryScore": 0.4725398148148149,
      "completionRate": 0.911111111111111,
      "costPerCompleted": 1.6376763103370775,
      "medianSec": 220.09676143858167,
      "warnings": 49.0
    },
    {
      "harness": "codex",
      "harnessLabel": "Codex",
      "comboCount": 2,
      "primaryScore": 0.4628166666666667,
      "completionRate": 1.0,
      "costPerCompleted": 1.72995937805,
      "medianSec": 81.41251796483994,
      "warnings": 52.0
    },
    {
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "comboCount": 9,
      "primaryScore": 0.45943703703703714,
      "completionRate": 0.9694444444444444,
      "costPerCompleted": 1.3145333065192057,
      "medianSec": 270.7347062163883,
      "warnings": 51.55555555555556
    }
  ],
  "funnel": {
    "title": "Construction funnel from raw TaskInstances to final benchmark tasks",
    "stages": [
      {
        "stage": "Raw MetaAgent TaskInstances",
        "count": 5291,
        "stage_type": "input"
      },
      {
        "stage": "Length filter",
        "count": 5181,
        "stage_type": "parallel_check",
        "status": "passed"
      },
      {
        "stage": "Public-Network Gate",
        "count": 5003,
        "stage_type": "serial_gate",
        "status": "passed"
      },
      {
        "stage": "Fixture lookup",
        "count": 4896,
        "stage_type": "parallel_check",
        "status": "passed"
      },
      {
        "stage": "Redaction recovery",
        "count": 4286,
        "stage_type": "parallel_check",
        "status": "high-confidence"
      },
      {
        "stage": "Mechanical Join",
        "count": 3813,
        "stage_type": "join",
        "status": "usable"
      },
      {
        "stage": "Self-Contained Review",
        "count": 1177,
        "stage_type": "serial_gate",
        "status": "kept"
      },
      {
        "stage": "Package + Preflight",
        "count": 852,
        "stage_type": "final_pool",
        "status": "benchmark tasks"
      }
    ],
    "note": "The first three checks are parallel early checks; later stages are serial gates/packaging steps."
  },
  "artifactInsights": {
    "artifactOverall": [
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.6522758620689657
      },
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.5746718750000002
      },
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.6651406250000002
      },
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.6404222222222223
      },
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.5463250000000002
      },
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.6059062500000001
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.5154827586206897
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.7370000000000002
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.48847619047619056
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.6438358208955225
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.46597368421052643
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.6016406250000002
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.596949152542373
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.624413043478261
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.5211702127659575
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.6211304347826089
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.4597826086956523
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.5785227272727274
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.45891666666666675
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.7336153846153847
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.5918235294117647
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.6693333333333334
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.2684
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.5383703703703705
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.5087816091954024
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.6916507936507937
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.47212903225806463
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.6082923076923078
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.38715384615384624
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.6221269841269843
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.3208275862068966
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.7656666666666668
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.4409166666666668
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.6781111111111113
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.06625000000000002
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.5156600000000001
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.4011609195402299
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.5590000000000002
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.4831250000000001
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.409725925925926
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.42605000000000004
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.5405937500000001
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.24897701149425294
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.38309523809523816
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.3990468750000001
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.25611764705882356
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.12115000000000002
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.16331250000000003
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "artifact_type_bucket": "code_json_other",
        "artifact_label": "Code/JSON",
        "score": 0.26651562500000003
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "artifact_type_bucket": "final_response_only",
        "artifact_label": "TXT",
        "score": 0.341
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "artifact_type_bucket": "html",
        "artifact_label": "HTML",
        "score": 0.29323913043478267
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "artifact_type_bucket": "md",
        "artifact_label": "Markdown",
        "score": 0.21552525252525256
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "artifact_type_bucket": "pptx",
        "artifact_label": "Slides",
        "score": 0.1025666666666667
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "artifact_type_bucket": "xlsx",
        "artifact_label": "Sheet",
        "score": 0.23700000000000007
      }
    ],
    "columns": [
      "code_json_other",
      "final_response_only",
      "html",
      "md",
      "pptx",
      "xlsx"
    ],
    "models": [
      "gpt-5.5",
      "sonnet-4.6",
      "kimi-k2.6",
      "deepseek-v4-pro",
      "opus-4.6",
      "MiniMax-M3",
      "haiku-4.5",
      "gpt-4.1-mini",
      "qwen3-235b-a22b"
    ]
  },
  "dimensionProfile": {
    "overall": [
      {
        "dimension": "Accuracy",
        "value": 0.4280693215424144
      },
      {
        "dimension": "Relevance",
        "value": 0.5792549735558119
      },
      {
        "dimension": "Depth",
        "value": 0.4837203928165579
      },
      {
        "dimension": "Utility",
        "value": 0.4872455891967108
      },
      {
        "dimension": "Quality",
        "value": 0.5808691443551299
      }
    ],
    "models": [
      {
        "model": "gpt-5.5",
        "model_label": "GPT-5.5",
        "score_avg": 0.6353689727463314,
        "Accuracy": 0.5563522012578612,
        "Relevance": 0.7158071278825999,
        "Depth": 0.6350943396226417,
        "Utility": 0.637442348008386,
        "Quality": 0.7079454926624735
      },
      {
        "model": "sonnet-4.6",
        "model_label": "Sonnet 4.6",
        "score_avg": 0.5990974576271187,
        "Accuracy": 0.5254025423728806,
        "Relevance": 0.6716101694915249,
        "Depth": 0.5988771186440678,
        "Utility": 0.6006567796610168,
        "Quality": 0.6724788135593224
      },
      {
        "model": "kimi-k2.6",
        "model_label": "Kimi K2.6",
        "score_avg": 0.5872791411042946,
        "Accuracy": 0.5073312883435577,
        "Relevance": 0.6687116564417174,
        "Depth": 0.5858588957055212,
        "Utility": 0.5854907975460123,
        "Quality": 0.6706748466257665
      },
      {
        "model": "deepseek-v4-pro",
        "model_label": "DeepSeek V4 Pro",
        "score_avg": 0.5786222222222223,
        "Accuracy": 0.500166666666666,
        "Relevance": 0.6654999999999993,
        "Depth": 0.5746388888888888,
        "Utility": 0.5764444444444444,
        "Quality": 0.6525555555555556
      },
      {
        "model": "opus-4.6",
        "model_label": "Opus 4.6",
        "score_avg": 0.5731303418803421,
        "Accuracy": 0.501282051282051,
        "Relevance": 0.6485683760683754,
        "Depth": 0.5660897435897436,
        "Utility": 0.5785470085470091,
        "Quality": 0.6410470085470084
      },
      {
        "model": "MiniMax-M3",
        "model_label": "MiniMax-M3",
        "score_avg": 0.5201893491124262,
        "Accuracy": 0.42748520710059174,
        "Relevance": 0.611153846153846,
        "Depth": 0.5277514792899413,
        "Utility": 0.5241715976331363,
        "Quality": 0.5932840236686394
      },
      {
        "model": "haiku-4.5",
        "model_label": "Haiku 4.5",
        "score_avg": 0.4654623430962344,
        "Accuracy": 0.3878870292887033,
        "Relevance": 0.5521548117154809,
        "Depth": 0.4508368200836823,
        "Utility": 0.45725941422594174,
        "Quality": 0.5704602510460246
      },
      {
        "model": "gpt-4.1-mini",
        "model_label": "GPT-4.1-mini",
        "score_avg": 0.2672405857740586,
        "Accuracy": 0.24433054393305423,
        "Relevance": 0.3556694560669454,
        "Depth": 0.2147907949790795,
        "Utility": 0.21658995815899568,
        "Quality": 0.36531380753138026
      },
      {
        "model": "qwen3-235b-a22b",
        "model_label": "Qwen3-235B-A22B",
        "score_avg": 0.24257670454545457,
        "Accuracy": 0.20238636363636342,
        "Relevance": 0.3241193181818181,
        "Depth": 0.19954545454545453,
        "Utility": 0.20860795454545433,
        "Quality": 0.35406249999999967
      }
    ],
    "dimensions": {
      "grounded_accuracy": "Accuracy",
      "task_relevance": "Relevance",
      "substantive_depth": "Depth",
      "practical_utility": "Utility",
      "communication_quality": "Quality"
    },
    "comboOptions": [
      {
        "combo": "codex/gpt-5.5",
        "harness": "codex",
        "harnessLabel": "Codex",
        "model": "gpt-5.5",
        "primaryScore": 0.6632416666666667,
        "rank": 1,
        "values": {
          "Accuracy": 0.5563522012578612,
          "Relevance": 0.7158071278825999,
          "Depth": 0.6350943396226417,
          "Utility": 0.637442348008386,
          "Quality": 0.7079454926624735
        },
        "sourceLevel": "model"
      },
      {
        "combo": "claudecode/sonnet-4.6",
        "harness": "claudecode",
        "harnessLabel": "Claude Code",
        "model": "sonnet-4.6",
        "primaryScore": 0.6440916666666667,
        "rank": 2,
        "values": {
          "Accuracy": 0.5254025423728806,
          "Relevance": 0.6716101694915249,
          "Depth": 0.5988771186440678,
          "Utility": 0.6006567796610168,
          "Quality": 0.6724788135593224
        },
        "sourceLevel": "model"
      },
      {
        "combo": "claudecode/opus-4.6",
        "harness": "claudecode",
        "harnessLabel": "Claude Code",
        "model": "opus-4.6",
        "primaryScore": 0.6351333333333334,
        "rank": 3,
        "values": {
          "Accuracy": 0.501282051282051,
          "Relevance": 0.6485683760683754,
          "Depth": 0.5660897435897436,
          "Utility": 0.5785470085470091,
          "Quality": 0.6410470085470084
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/sonnet-4.6",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "sonnet-4.6",
        "primaryScore": 0.6318166666666668,
        "rank": 4,
        "values": {
          "Accuracy": 0.5254025423728806,
          "Relevance": 0.6716101694915249,
          "Depth": 0.5988771186440678,
          "Utility": 0.6006567796610168,
          "Quality": 0.6724788135593224
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/gpt-5.5",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "gpt-5.5",
        "primaryScore": 0.6289000000000001,
        "rank": 5,
        "values": {
          "Accuracy": 0.5563522012578612,
          "Relevance": 0.7158071278825999,
          "Depth": 0.6350943396226417,
          "Utility": 0.637442348008386,
          "Quality": 0.7079454926624735
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/sonnet-4.6",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "sonnet-4.6",
        "primaryScore": 0.6230333333333334,
        "rank": 6,
        "values": {
          "Accuracy": 0.5254025423728806,
          "Relevance": 0.6716101694915249,
          "Depth": 0.5988771186440678,
          "Utility": 0.6006567796610168,
          "Quality": 0.6724788135593224
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/gpt-5.5",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "gpt-5.5",
        "primaryScore": 0.6196333333333334,
        "rank": 7,
        "values": {
          "Accuracy": 0.5563522012578612,
          "Relevance": 0.7158071278825999,
          "Depth": 0.6350943396226417,
          "Utility": 0.637442348008386,
          "Quality": 0.7079454926624735
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/gpt-5.5",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "gpt-5.5",
        "primaryScore": 0.6138166666666668,
        "rank": 8,
        "values": {
          "Accuracy": 0.5563522012578612,
          "Relevance": 0.7158071278825999,
          "Depth": 0.6350943396226417,
          "Utility": 0.637442348008386,
          "Quality": 0.7079454926624735
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/opus-4.6",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "opus-4.6",
        "primaryScore": 0.6019583333333335,
        "rank": 9,
        "values": {
          "Accuracy": 0.501282051282051,
          "Relevance": 0.6485683760683754,
          "Depth": 0.5660897435897436,
          "Utility": 0.5785470085470091,
          "Quality": 0.6410470085470084
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/deepseek-v4-pro",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "deepseek-v4-pro",
        "primaryScore": 0.5882000000000002,
        "rank": 10,
        "values": {
          "Accuracy": 0.500166666666666,
          "Relevance": 0.6654999999999993,
          "Depth": 0.5746388888888888,
          "Utility": 0.5764444444444444,
          "Quality": 0.6525555555555556
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/deepseek-v4-pro",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "deepseek-v4-pro",
        "primaryScore": 0.5855250000000002,
        "rank": 11,
        "values": {
          "Accuracy": 0.500166666666666,
          "Relevance": 0.6654999999999993,
          "Depth": 0.5746388888888888,
          "Utility": 0.5764444444444444,
          "Quality": 0.6525555555555556
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/opus-4.6",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "opus-4.6",
        "primaryScore": 0.5726833333333334,
        "rank": 12,
        "values": {
          "Accuracy": 0.501282051282051,
          "Relevance": 0.6485683760683754,
          "Depth": 0.5660897435897436,
          "Utility": 0.5785470085470091,
          "Quality": 0.6410470085470084
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/deepseek-v4-pro",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "deepseek-v4-pro",
        "primaryScore": 0.5621416666666668,
        "rank": 13,
        "values": {
          "Accuracy": 0.500166666666666,
          "Relevance": 0.6654999999999993,
          "Depth": 0.5746388888888888,
          "Utility": 0.5764444444444444,
          "Quality": 0.6525555555555556
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/kimi-k2.6",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "kimi-k2.6",
        "primaryScore": 0.5613083333333334,
        "rank": 14,
        "values": {
          "Accuracy": 0.5073312883435577,
          "Relevance": 0.6687116564417174,
          "Depth": 0.5858588957055212,
          "Utility": 0.5854907975460123,
          "Quality": 0.6706748466257665
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/MiniMax-M3",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "MiniMax-M3",
        "primaryScore": 0.5246250000000001,
        "rank": 15,
        "values": {
          "Accuracy": 0.42748520710059174,
          "Relevance": 0.611153846153846,
          "Depth": 0.5277514792899413,
          "Utility": 0.5241715976331363,
          "Quality": 0.5932840236686394
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/MiniMax-M3",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "MiniMax-M3",
        "primaryScore": 0.5195916666666668,
        "rank": 16,
        "values": {
          "Accuracy": 0.42748520710059174,
          "Relevance": 0.611153846153846,
          "Depth": 0.5277514792899413,
          "Utility": 0.5241715976331363,
          "Quality": 0.5932840236686394
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/kimi-k2.6",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "kimi-k2.6",
        "primaryScore": 0.5192583333333335,
        "rank": 17,
        "values": {
          "Accuracy": 0.5073312883435577,
          "Relevance": 0.6687116564417174,
          "Depth": 0.5858588957055212,
          "Utility": 0.5854907975460123,
          "Quality": 0.6706748466257665
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/kimi-k2.6",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "kimi-k2.6",
        "primaryScore": 0.5148750000000001,
        "rank": 18,
        "values": {
          "Accuracy": 0.5073312883435577,
          "Relevance": 0.6687116564417174,
          "Depth": 0.5858588957055212,
          "Utility": 0.5854907975460123,
          "Quality": 0.6706748466257665
        },
        "sourceLevel": "model"
      },
      {
        "combo": "claudecode/haiku-4.5",
        "harness": "claudecode",
        "harnessLabel": "Claude Code",
        "model": "haiku-4.5",
        "primaryScore": 0.5132833333333334,
        "rank": 19,
        "values": {
          "Accuracy": 0.3878870292887033,
          "Relevance": 0.5521548117154809,
          "Depth": 0.4508368200836823,
          "Utility": 0.45725941422594174,
          "Quality": 0.5704602510460246
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/haiku-4.5",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "haiku-4.5",
        "primaryScore": 0.5066750000000001,
        "rank": 20,
        "values": {
          "Accuracy": 0.3878870292887033,
          "Relevance": 0.5521548117154809,
          "Depth": 0.4508368200836823,
          "Utility": 0.45725941422594174,
          "Quality": 0.5704602510460246
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/sonnet-4.6",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "sonnet-4.6",
        "primaryScore": 0.4575083333333334,
        "rank": 21,
        "values": {
          "Accuracy": 0.5254025423728806,
          "Relevance": 0.6716101694915249,
          "Depth": 0.5988771186440678,
          "Utility": 0.6006567796610168,
          "Quality": 0.6724788135593224
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/haiku-4.5",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "haiku-4.5",
        "primaryScore": 0.4293333333333334,
        "rank": 22,
        "values": {
          "Accuracy": 0.3878870292887033,
          "Relevance": 0.5521548117154809,
          "Depth": 0.4508368200836823,
          "Utility": 0.45725941422594174,
          "Quality": 0.5704602510460246
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/opus-4.6",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "opus-4.6",
        "primaryScore": 0.42543333333333344,
        "rank": 23,
        "values": {
          "Accuracy": 0.501282051282051,
          "Relevance": 0.6485683760683754,
          "Depth": 0.5660897435897436,
          "Utility": 0.5785470085470091,
          "Quality": 0.6410470085470084
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/MiniMax-M3",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "MiniMax-M3",
        "primaryScore": 0.4209833333333334,
        "rank": 24,
        "values": {
          "Accuracy": 0.42748520710059174,
          "Relevance": 0.611153846153846,
          "Depth": 0.5277514792899413,
          "Utility": 0.5241715976331363,
          "Quality": 0.5932840236686394
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/haiku-4.5",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "haiku-4.5",
        "primaryScore": 0.40480000000000005,
        "rank": 25,
        "values": {
          "Accuracy": 0.3878870292887033,
          "Relevance": 0.5521548117154809,
          "Depth": 0.4508368200836823,
          "Utility": 0.45725941422594174,
          "Quality": 0.5704602510460246
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/gpt-4.1-mini",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.28585000000000005,
        "rank": 26,
        "values": {
          "Accuracy": 0.24433054393305423,
          "Relevance": 0.3556694560669454,
          "Depth": 0.2147907949790795,
          "Utility": 0.21658995815899568,
          "Quality": 0.36531380753138026
        },
        "sourceLevel": "model"
      },
      {
        "combo": "hermes/qwen3-235b-a22b",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "qwen3-235b-a22b",
        "primaryScore": 0.27025000000000005,
        "rank": 27,
        "values": {
          "Accuracy": 0.20238636363636342,
          "Relevance": 0.3241193181818181,
          "Depth": 0.19954545454545453,
          "Utility": 0.20860795454545433,
          "Quality": 0.35406249999999967
        },
        "sourceLevel": "model"
      },
      {
        "combo": "codex/gpt-4.1-mini",
        "harness": "codex",
        "harnessLabel": "Codex",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.2623916666666667,
        "rank": 28,
        "values": {
          "Accuracy": 0.24433054393305423,
          "Relevance": 0.3556694560669454,
          "Depth": 0.2147907949790795,
          "Utility": 0.21658995815899568,
          "Quality": 0.36531380753138026
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/gpt-4.1-mini",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.26001666666666673,
        "rank": 29,
        "values": {
          "Accuracy": 0.24433054393305423,
          "Relevance": 0.3556694560669454,
          "Depth": 0.2147907949790795,
          "Utility": 0.21658995815899568,
          "Quality": 0.36531380753138026
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/gpt-4.1-mini",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.25625000000000003,
        "rank": 30,
        "values": {
          "Accuracy": 0.24433054393305423,
          "Relevance": 0.3556694560669454,
          "Depth": 0.2147907949790795,
          "Utility": 0.21658995815899568,
          "Quality": 0.36531380753138026
        },
        "sourceLevel": "model"
      },
      {
        "combo": "deepagents/qwen3-235b-a22b",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "qwen3-235b-a22b",
        "primaryScore": 0.24128333333333338,
        "rank": 31,
        "values": {
          "Accuracy": 0.20238636363636342,
          "Relevance": 0.3241193181818181,
          "Depth": 0.19954545454545453,
          "Utility": 0.20860795454545433,
          "Quality": 0.35406249999999967
        },
        "sourceLevel": "model"
      },
      {
        "combo": "openclaw/qwen3-235b-a22b",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "qwen3-235b-a22b",
        "primaryScore": 0.20002500000000004,
        "rank": 32,
        "values": {
          "Accuracy": 0.20238636363636342,
          "Relevance": 0.3241193181818181,
          "Depth": 0.19954545454545453,
          "Utility": 0.20860795454545433,
          "Quality": 0.35406249999999967
        },
        "sourceLevel": "model"
      }
    ]
  },
  "benchmarkStats": {
    "A_role_classes": {
      "data": [
        {
          "role_class": "Product / project",
          "task_count": 220
        },
        {
          "role_class": "Engineering / IT",
          "task_count": 174
        },
        {
          "role_class": "HR / admin",
          "task_count": 102
        },
        {
          "role_class": "Executive",
          "task_count": 89
        },
        {
          "role_class": "Sales / customer",
          "task_count": 88
        },
        {
          "role_class": "Marketing",
          "task_count": 77
        },
        {
          "role_class": "Finance / ops",
          "task_count": 64
        },
        {
          "role_class": "Others",
          "task_count": 38
        }
      ],
      "fields": {
        "label": "role_class",
        "value": "task_count"
      },
      "unit": "tasks"
    },
    "B_skill_subclasses": {
      "data": [
        {
          "role_class": "Product / project",
          "subclass_count": 6,
          "instance_counts_by_subclass_json": [
            24,
            24,
            28,
            29,
            54,
            61
          ],
          "total_instances": 220
        },
        {
          "role_class": "Engineering / IT",
          "subclass_count": 9,
          "instance_counts_by_subclass_json": [
            8,
            9,
            14,
            14,
            16,
            17,
            24,
            34,
            38
          ],
          "total_instances": 174
        },
        {
          "role_class": "HR / admin",
          "subclass_count": 6,
          "instance_counts_by_subclass_json": [
            8,
            8,
            16,
            18,
            26,
            26
          ],
          "total_instances": 102
        },
        {
          "role_class": "Executive",
          "subclass_count": 6,
          "instance_counts_by_subclass_json": [
            10,
            10,
            11,
            11,
            18,
            29
          ],
          "total_instances": 89
        },
        {
          "role_class": "Sales / customer",
          "subclass_count": 6,
          "instance_counts_by_subclass_json": [
            12,
            12,
            14,
            14,
            14,
            22
          ],
          "total_instances": 88
        },
        {
          "role_class": "Marketing",
          "subclass_count": 6,
          "instance_counts_by_subclass_json": [
            7,
            9,
            10,
            13,
            19,
            19
          ],
          "total_instances": 77
        },
        {
          "role_class": "Finance / ops",
          "subclass_count": 6,
          "instance_counts_by_subclass_json": [
            6,
            6,
            8,
            12,
            13,
            19
          ],
          "total_instances": 64
        }
      ],
      "fields": {
        "role": "role_class",
        "subclass_count": "subclass_count",
        "distribution": "instance_counts_by_subclass_json",
        "total": "total_instances"
      },
      "unit": "tasks"
    },
    "C_input_fixture_files": {
      "data": [
        {
          "fixture_type": "MD",
          "file_count": 209
        },
        {
          "fixture_type": "DOC/DOCX",
          "file_count": 131
        },
        {
          "fixture_type": "Image",
          "file_count": 114
        },
        {
          "fixture_type": "PDF",
          "file_count": 60
        },
        {
          "fixture_type": "Sheet",
          "file_count": 49
        },
        {
          "fixture_type": "Code",
          "file_count": 46
        },
        {
          "fixture_type": "HTML",
          "file_count": 31
        },
        {
          "fixture_type": "Other",
          "file_count": 23
        },
        {
          "fixture_type": "Slides",
          "file_count": 19
        },
        {
          "fixture_type": "Archive/package",
          "file_count": 18
        },
        {
          "fixture_type": "TXT",
          "file_count": 10
        },
        {
          "fixture_type": "Skill/package",
          "file_count": 8
        },
        {
          "fixture_type": "JSON",
          "file_count": 1
        }
      ],
      "task_coverage": [
        {
          "fixture_type": "MD",
          "task_count": 145
        },
        {
          "fixture_type": "DOC/DOCX",
          "task_count": 106
        },
        {
          "fixture_type": "Image",
          "task_count": 73
        },
        {
          "fixture_type": "PDF",
          "task_count": 58
        },
        {
          "fixture_type": "Sheet",
          "task_count": 35
        },
        {
          "fixture_type": "HTML",
          "task_count": 25
        },
        {
          "fixture_type": "Slides",
          "task_count": 19
        },
        {
          "fixture_type": "Archive/package",
          "task_count": 17
        },
        {
          "fixture_type": "Other",
          "task_count": 13
        },
        {
          "fixture_type": "TXT",
          "task_count": 10
        },
        {
          "fixture_type": "Skill/package",
          "task_count": 7
        },
        {
          "fixture_type": "Code",
          "task_count": 7
        },
        {
          "fixture_type": "JSON",
          "task_count": 1
        }
      ],
      "display_data": [
        {
          "fixture_type": "MD",
          "file_count": 209
        },
        {
          "fixture_type": "DOC/DOCX",
          "file_count": 131
        },
        {
          "fixture_type": "Image",
          "file_count": 114
        },
        {
          "fixture_type": "PDF",
          "file_count": 60
        },
        {
          "fixture_type": "Sheet",
          "file_count": 49
        },
        {
          "fixture_type": "Code",
          "file_count": 46
        },
        {
          "fixture_type": "HTML",
          "file_count": 31
        },
        {
          "fixture_type": "Other",
          "file_count": 23
        },
        {
          "fixture_type": "Slides",
          "file_count": 19
        },
        {
          "fixture_type": "Archive/package",
          "file_count": 18
        },
        {
          "fixture_type": "TXT",
          "file_count": 10
        },
        {
          "fixture_type": "Skill/package",
          "file_count": 8
        },
        {
          "fixture_type": "JSON",
          "file_count": 1
        }
      ],
      "fields": {
        "label": "fixture_type",
        "value": "file_count"
      },
      "unit": "deduplicated input files"
    },
    "D_expected_deliverables": {
      "data": [
        {
          "deliverable_type": "MD",
          "requirement_count": 350
        },
        {
          "deliverable_type": "TXT",
          "requirement_count": 283
        },
        {
          "deliverable_type": "HTML",
          "requirement_count": 79
        },
        {
          "deliverable_type": "DOC/DOCX",
          "requirement_count": 54
        },
        {
          "deliverable_type": "Sheet",
          "requirement_count": 38
        },
        {
          "deliverable_type": "Slides",
          "requirement_count": 29
        },
        {
          "deliverable_type": "Other files",
          "requirement_count": 20
        },
        {
          "deliverable_type": "Image",
          "requirement_count": 11
        },
        {
          "deliverable_type": "PDF",
          "requirement_count": 6
        },
        {
          "deliverable_type": "JSON",
          "requirement_count": 6
        },
        {
          "deliverable_type": "Skill/package",
          "requirement_count": 5
        },
        {
          "deliverable_type": "Code",
          "requirement_count": 4
        },
        {
          "deliverable_type": "Archive/package",
          "requirement_count": 2
        }
      ],
      "display_data": [
        {
          "deliverable_type": "MD",
          "requirement_count": 350
        },
        {
          "deliverable_type": "TXT",
          "requirement_count": 283
        },
        {
          "deliverable_type": "HTML",
          "requirement_count": 79
        },
        {
          "deliverable_type": "DOC/DOCX",
          "requirement_count": 54
        },
        {
          "deliverable_type": "Sheet",
          "requirement_count": 38
        },
        {
          "deliverable_type": "Slides",
          "requirement_count": 29
        },
        {
          "deliverable_type": "Other files",
          "requirement_count": 20
        },
        {
          "deliverable_type": "Image",
          "requirement_count": 11
        },
        {
          "deliverable_type": "PDF",
          "requirement_count": 6
        },
        {
          "deliverable_type": "JSON",
          "requirement_count": 6
        },
        {
          "deliverable_type": "Skill/package",
          "requirement_count": 5
        },
        {
          "deliverable_type": "Code",
          "requirement_count": 4
        },
        {
          "deliverable_type": "Archive/package",
          "requirement_count": 2
        }
      ],
      "fields": {
        "label": "deliverable_type",
        "value": "requirement_count"
      },
      "unit": "requirements"
    }
  },
  "metricNotes": {
    "primaryScore": "Primary strict failure-zero score used in the paper figures: text tasks use Sonnet text judge; visual tasks use Sonnet visual judge; failed runs score zero.",
    "attributableScore": "Diagnostic attributable-failure-zero score: attributable agent failures score zero; sandbox infrastructure failures are excluded.",
    "completedScore": "Average over completed judge-valid tasks.",
    "costRmb": "Agent run cost plus official primary judge costs in RMB."
  }
};
