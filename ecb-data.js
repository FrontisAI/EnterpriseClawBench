window.ECB_LEADERBOARD_DATA = {
  "meta": {
    "generated_at": "2026-06-12T18:04:07",
    "board_id": "kept120_32combo_current",
    "source": "public release leaderboard data",
    "notes": [
      "This public dataset contains aggregate leaderboard metrics only; raw prompts, model responses, artifacts, and private run paths are not included."
    ],
    "site_generated_at": "2026-06-22T19:59:01",
    "source_tiers": {
      "leaderboard": "normalized_metrics",
      "task_matrix": "normalized_metrics",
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
      "completedScore": 0.6744830508474577,
      "ruleAvg": 0.9471064814814815,
      "visualAvg": 0.665377049180328,
      "visualN": 61,
      "textN": 120,
      "missingN": 2,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 383.685066232,
      "costPerCompleted": 3.1973755519333333,
      "medianSec": 117.24368071556091,
      "avgSec": 138.93895245393117,
      "toolCallAvg": 13.116666666666667,
      "turnAvg": 1.9666666666666666,
      "totalTokens": 69494047,
      "evidenceWarnings": 50,
      "rank": 1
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
      "primaryScore": 0.6592869565217392,
      "completedScore": 0.6769464285714287,
      "ruleAvg": 0.9351594325045652,
      "visualAvg": 0.6552166666666668,
      "visualN": 60,
      "textN": 113,
      "missingN": 1,
      "attributableFail0N": 2,
      "sandboxExcludedN": 5,
      "costRmb": 311.1637125,
      "costPerCompleted": 2.7536611725663716,
      "medianSec": 220.48266124725342,
      "avgSec": 473.73006571710636,
      "toolCallAvg": 11.823008849557523,
      "turnAvg": 12.823008849557523,
      "totalTokens": 35862423,
      "evidenceWarnings": 39,
      "rank": 2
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
      "primaryScore": 0.6550084745762713,
      "completedScore": 0.6663017241379311,
      "ruleAvg": 0.9260324186171643,
      "visualAvg": 0.6529830508474577,
      "visualN": 59,
      "textN": 118,
      "missingN": 2,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 326.233095,
      "costPerCompleted": 2.764687245762712,
      "medianSec": 161.76734483242035,
      "avgSec": 275.0150601601197,
      "toolCallAvg": 9.898305084745763,
      "turnAvg": 1.9745762711864407,
      "totalTokens": 38843506,
      "evidenceWarnings": 51,
      "rank": 3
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
      "primaryScore": 0.6395593220338984,
      "completedScore": 0.6505862068965519,
      "ruleAvg": 0.9363229755178908,
      "visualAvg": 0.6781666666666667,
      "visualN": 60,
      "textN": 118,
      "missingN": 2,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 470.62098326,
      "costPerCompleted": 3.9883134174576274,
      "medianSec": 137.54000389575958,
      "avgSec": 201.34946311328372,
      "toolCallAvg": 16.88135593220339,
      "turnAvg": 17.88135593220339,
      "totalTokens": 47225844,
      "evidenceWarnings": 48,
      "rank": 4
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
      "primaryScore": 0.6354433962264152,
      "completedScore": 0.6476634615384617,
      "ruleAvg": 0.937962962962963,
      "visualAvg": 0.6369600000000001,
      "visualN": 50,
      "textN": 105,
      "missingN": 1,
      "attributableFail0N": 1,
      "sandboxExcludedN": 14,
      "costRmb": 74.5394989,
      "costPerCompleted": 0.7098999895238095,
      "medianSec": 462.30649971961975,
      "avgSec": 842.0059774625869,
      "toolCallAvg": 8.504761904761905,
      "turnAvg": 7.857142857142857,
      "totalTokens": 23195367,
      "evidenceWarnings": 36,
      "rank": 5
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
      "completedScore": 0.6514188034188035,
      "ruleAvg": 0.9412731481481482,
      "visualAvg": 0.6235245901639346,
      "visualN": 61,
      "textN": 118,
      "missingN": 3,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 711.0415173600001,
      "costPerCompleted": 5.925345978,
      "medianSec": 214.86611449718475,
      "avgSec": 288.74613988995554,
      "toolCallAvg": 12.258333333333333,
      "turnAvg": 1.9916666666666667,
      "totalTokens": 51819154,
      "evidenceWarnings": 50,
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
      "primaryScore": 0.6248403361344539,
      "completedScore": 0.6759636363636364,
      "ruleAvg": 0.9452614379084967,
      "visualAvg": 0.6527384615384617,
      "visualN": 65,
      "textN": 110,
      "missingN": 9,
      "attributableFail0N": 0,
      "sandboxExcludedN": 1,
      "costRmb": 529.250513112,
      "costPerCompleted": 4.447483303462185,
      "medianSec": 166.9674093723297,
      "avgSec": 208.81092186535105,
      "toolCallAvg": 11.521008403361344,
      "turnAvg": 11.050420168067227,
      "totalTokens": 32238661,
      "evidenceWarnings": 40,
      "rank": 7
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
      "primaryScore": 0.6247454545454546,
      "completedScore": 0.6483207547169813,
      "ruleAvg": 0.9425080834803057,
      "visualAvg": 0.6028750000000002,
      "visualN": 56,
      "textN": 108,
      "missingN": 2,
      "attributableFail0N": 2,
      "sandboxExcludedN": 10,
      "costRmb": 474.50267704,
      "costPerCompleted": 4.393543305925926,
      "medianSec": 283.09596049785614,
      "avgSec": 488.64075058477897,
      "toolCallAvg": 12.88888888888889,
      "turnAvg": 13.88888888888889,
      "totalTokens": 33696744,
      "evidenceWarnings": 36,
      "rank": 8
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
      "completedScore": 0.6616283185840709,
      "ruleAvg": 0.9144562795878586,
      "visualAvg": 0.6589090909090911,
      "visualN": 55,
      "textN": 114,
      "missingN": 1,
      "attributableFail0N": 6,
      "sandboxExcludedN": 0,
      "costRmb": 312.29028525,
      "costPerCompleted": 2.7393884671052633,
      "medianSec": 209.97187793254852,
      "avgSec": 272.62613009360797,
      "toolCallAvg": 8.5,
      "turnAvg": 9.219298245614034,
      "totalTokens": 37275627,
      "evidenceWarnings": 45,
      "rank": 9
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
      "primaryScore": 0.6178500000000001,
      "completedScore": 0.636958762886598,
      "ruleAvg": 0.9264820213799805,
      "visualAvg": 0.6150576923076925,
      "visualN": 52,
      "textN": 96,
      "missingN": 1,
      "attributableFail0N": 2,
      "sandboxExcludedN": 20,
      "costRmb": 185.59585520000002,
      "costPerCompleted": 1.8938352571428574,
      "medianSec": 305.91182601451874,
      "avgSec": 681.2393812525029,
      "toolCallAvg": 21.142857142857142,
      "turnAvg": 22.142857142857142,
      "totalTokens": 166801158,
      "evidenceWarnings": 39,
      "rank": 10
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
      "completedScore": 0.6405043478260871,
      "ruleAvg": 0.9423679529282978,
      "visualAvg": 0.6604098360655739,
      "visualN": 61,
      "textN": 116,
      "missingN": 1,
      "attributableFail0N": 4,
      "sandboxExcludedN": 0,
      "costRmb": 461.50215131199997,
      "costPerCompleted": 3.978466821655172,
      "medianSec": 136.7730622291565,
      "avgSec": 172.152513495807,
      "toolCallAvg": 7.931034482758621,
      "turnAvg": 7.724137931034483,
      "totalTokens": 24836206,
      "evidenceWarnings": 37,
      "rank": 11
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
      "completedScore": 0.6627064220183487,
      "ruleAvg": 0.9441161616161616,
      "visualAvg": 0.6535178571428573,
      "visualN": 56,
      "textN": 110,
      "missingN": 1,
      "attributableFail0N": 10,
      "sandboxExcludedN": 0,
      "costRmb": 504.78353373,
      "costPerCompleted": 4.588941215727273,
      "medianSec": 237.79434549808502,
      "avgSec": 269.9125850092281,
      "toolCallAvg": 9.545454545454545,
      "turnAvg": 9.372727272727273,
      "totalTokens": 36659024,
      "evidenceWarnings": 44,
      "rank": 12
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
      "completedScore": 0.5931428571428573,
      "ruleAvg": 0.9290682939842604,
      "visualAvg": 0.5374307692307694,
      "visualN": 65,
      "textN": 119,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 0,
      "costRmb": 39.88268902675,
      "costPerCompleted": 0.33514864728361343,
      "medianSec": 315.4509677886963,
      "avgSec": 398.533366934592,
      "toolCallAvg": 18.45378151260504,
      "turnAvg": 17.69747899159664,
      "totalTokens": 86743796,
      "evidenceWarnings": 54,
      "rank": 13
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
      "completedScore": 0.5855250000000002,
      "ruleAvg": 0.9386937830687831,
      "visualAvg": 0.48651612903225816,
      "visualN": 62,
      "textN": 120,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 32.77010536225,
      "costPerCompleted": 0.27308421135208333,
      "medianSec": 343.0557482242584,
      "avgSec": 482.7272852142652,
      "toolCallAvg": 16.133333333333333,
      "turnAvg": 14.633333333333333,
      "totalTokens": 56301709,
      "evidenceWarnings": 82,
      "rank": 14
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
      "completedScore": 0.5668655462184875,
      "ruleAvg": 0.9459027777777779,
      "visualAvg": 0.5027096774193549,
      "visualN": 62,
      "textN": 120,
      "missingN": 1,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 28.93345157675,
      "costPerCompleted": 0.24111209647291665,
      "medianSec": 264.43418550491333,
      "avgSec": 374.4106177806854,
      "toolCallAvg": 18.058333333333334,
      "turnAvg": 18.833333333333332,
      "totalTokens": 58556063,
      "evidenceWarnings": 69,
      "rank": 15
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
      "primaryScore": 0.5620982142857144,
      "completedScore": 0.5829166666666667,
      "ruleAvg": 0.9339212228101117,
      "visualAvg": 0.41676923076923084,
      "visualN": 52,
      "textN": 108,
      "missingN": 0,
      "attributableFail0N": 4,
      "sandboxExcludedN": 8,
      "costRmb": 72.8587515,
      "costPerCompleted": 0.6746180694444445,
      "medianSec": 476.5036574602127,
      "avgSec": 733.443874573266,
      "toolCallAvg": 12.99074074074074,
      "turnAvg": 11.777777777777779,
      "totalTokens": 40097806,
      "evidenceWarnings": 157,
      "rank": 16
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
      "primaryScore": 0.551778761061947,
      "completedScore": 0.5827196261682244,
      "ruleAvg": 0.939122533748702,
      "visualAvg": 0.43571153846153854,
      "visualN": 52,
      "textN": 107,
      "missingN": 0,
      "attributableFail0N": 6,
      "sandboxExcludedN": 7,
      "costRmb": 107.99480556,
      "costPerCompleted": 1.009297248224299,
      "medianSec": 353.4601068496704,
      "avgSec": 517.0575462991947,
      "toolCallAvg": 23.317757009345794,
      "turnAvg": 24.317757009345794,
      "totalTokens": 56472537,
      "evidenceWarnings": 134,
      "rank": 17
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
      "completedScore": 0.5613603603603605,
      "ruleAvg": 0.8662025226757369,
      "visualAvg": 0.5795306122448981,
      "visualN": 49,
      "textN": 111,
      "missingN": 1,
      "attributableFail0N": 8,
      "sandboxExcludedN": 0,
      "costRmb": 108.21758410000001,
      "costPerCompleted": 0.9662284294642858,
      "medianSec": 289.7165789604187,
      "avgSec": 429.16604862042834,
      "toolCallAvg": 13.875,
      "turnAvg": 13.678571428571429,
      "totalTokens": 46848064,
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
      "completedScore": 0.5356000000000002,
      "ruleAvg": 0.9306382275132276,
      "visualAvg": 0.5688474576271187,
      "visualN": 59,
      "textN": 116,
      "missingN": 5,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 119.594975,
      "costPerCompleted": 0.9966247916666667,
      "medianSec": 82.598623752594,
      "avgSec": 132.79287673036256,
      "toolCallAvg": 7.233333333333333,
      "turnAvg": 1.9916666666666667,
      "totalTokens": 39178780,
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
      "completedScore": 0.524146551724138,
      "ruleAvg": 0.9439097390368576,
      "visualAvg": 0.5503174603174604,
      "visualN": 63,
      "textN": 118,
      "missingN": 2,
      "attributableFail0N": 2,
      "sandboxExcludedN": 0,
      "costRmb": 127.4224525,
      "costPerCompleted": 1.0798512923728814,
      "medianSec": 160.13615810871124,
      "avgSec": 286.8777504128925,
      "toolCallAvg": 12.38135593220339,
      "turnAvg": 13.38135593220339,
      "totalTokens": 38883923,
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
      "primaryScore": 0.4613529411764707,
      "completedScore": 0.4652627118644069,
      "ruleAvg": 0.7949993274145816,
      "visualAvg": 0.6312500000000001,
      "visualN": 32,
      "textN": 117,
      "missingN": 0,
      "attributableFail0N": 1,
      "sandboxExcludedN": 1,
      "costRmb": 141.6686025,
      "costPerCompleted": 1.200581377118644,
      "medianSec": 341.5551677942276,
      "avgSec": 460.42196666790267,
      "toolCallAvg": 5.627118644067797,
      "turnAvg": 5.9576271186440675,
      "totalTokens": 17082258,
      "evidenceWarnings": 21,
      "rank": 21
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
      "primaryScore": 0.44706194690265494,
      "completedScore": 0.549108695652174,
      "ruleAvg": 0.9246549344375431,
      "visualAvg": 0.43290476190476196,
      "visualN": 42,
      "textN": 92,
      "missingN": 0,
      "attributableFail0N": 21,
      "sandboxExcludedN": 7,
      "costRmb": 64.02446322,
      "costPerCompleted": 0.6959180784782609,
      "medianSec": 467.0343792438507,
      "avgSec": 760.5731139805006,
      "toolCallAvg": 14.66304347826087,
      "turnAvg": 13.597826086956522,
      "totalTokens": 36631781,
      "evidenceWarnings": 136,
      "rank": 22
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
      "primaryScore": 0.43661016949152553,
      "completedScore": 0.4683636363636365,
      "ruleAvg": 0.8515980265980266,
      "visualAvg": 0.5495434782608697,
      "visualN": 46,
      "textN": 111,
      "missingN": 1,
      "attributableFail0N": 7,
      "sandboxExcludedN": 2,
      "costRmb": 111.32080725,
      "costPerCompleted": 1.0028901554054055,
      "medianSec": 148.3782000541687,
      "avgSec": 292.3225077508806,
      "toolCallAvg": 8.00900900900901,
      "turnAvg": 8.63963963963964,
      "totalTokens": 37487845,
      "evidenceWarnings": 36,
      "rank": 23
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
      "primaryScore": 0.4326440677966103,
      "completedScore": 0.4439304347826088,
      "ruleAvg": 0.7920937584073177,
      "visualAvg": 0.6627428571428573,
      "visualN": 35,
      "textN": 115,
      "missingN": 3,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 378.84127561,
      "costPerCompleted": 3.2105192848305086,
      "medianSec": 272.3082025051117,
      "avgSec": 366.1287659891581,
      "toolCallAvg": 9.067796610169491,
      "turnAvg": 8.5,
      "totalTokens": 27651180,
      "evidenceWarnings": 22,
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
      "completedScore": 0.40480000000000005,
      "ruleAvg": 0.8129662698412699,
      "visualAvg": 0.5720000000000001,
      "visualN": 43,
      "textN": 120,
      "missingN": 0,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 103.2364125,
      "costPerCompleted": 0.8603034375,
      "medianSec": 145.32469582557678,
      "avgSec": 175.82761585911115,
      "toolCallAvg": 9.225,
      "turnAvg": 9.675,
      "totalTokens": 33479673,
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
      "completedScore": 0.29069491525423735,
      "ruleAvg": 0.7982969576719577,
      "visualAvg": 0.43368750000000006,
      "visualN": 32,
      "textN": 120,
      "missingN": 2,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 28.6482135,
      "costPerCompleted": 0.2387351125,
      "medianSec": 66.36361956596375,
      "avgSec": 99.47463997205098,
      "toolCallAvg": 6.558333333333334,
      "turnAvg": 6.983333333333333,
      "totalTokens": 18732320,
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
      "completedScore": 0.27483050847457635,
      "ruleAvg": 0.8650293450713619,
      "visualAvg": 0.35855000000000004,
      "visualN": 40,
      "textN": 119,
      "missingN": 1,
      "attributableFail0N": 1,
      "sandboxExcludedN": 0,
      "costRmb": 25.653421780000002,
      "costPerCompleted": 0.2155749729411765,
      "medianSec": 162.2273554801941,
      "avgSec": 219.56102950432722,
      "toolCallAvg": 4.436974789915967,
      "turnAvg": 5.445378151260504,
      "totalTokens": 13006596,
      "evidenceWarnings": 42,
      "rank": 27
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
      "primaryScore": 0.26442372881355936,
      "completedScore": 0.2666837606837607,
      "ruleAvg": 0.7513754371805219,
      "visualAvg": 0.4789000000000001,
      "visualN": 30,
      "textN": 117,
      "missingN": 1,
      "attributableFail0N": 0,
      "sandboxExcludedN": 2,
      "costRmb": 18.820409,
      "costPerCompleted": 0.15949499152542373,
      "medianSec": 65.59104585647583,
      "avgSec": 95.95215282601825,
      "toolCallAvg": 11.330508474576272,
      "turnAvg": 12.330508474576272,
      "totalTokens": 27491565,
      "evidenceWarnings": 29,
      "rank": 28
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
      "completedScore": 0.26459663865546224,
      "ruleAvg": 0.7706646825396825,
      "visualAvg": 0.43006666666666676,
      "visualN": 30,
      "textN": 120,
      "missingN": 1,
      "attributableFail0N": 0,
      "sandboxExcludedN": 0,
      "costRmb": 31.5051845,
      "costPerCompleted": 0.26254320416666665,
      "medianSec": 45.58135521411896,
      "avgSec": 60.51360693176587,
      "toolCallAvg": 6.475,
      "turnAvg": 1.9,
      "totalTokens": 17102500,
      "evidenceWarnings": 54,
      "rank": 29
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
      "primaryScore": 0.2585178571428572,
      "completedScore": 0.26321818181818185,
      "ruleAvg": 0.876923351923352,
      "visualAvg": 0.3264583333333334,
      "visualN": 48,
      "textN": 111,
      "missingN": 1,
      "attributableFail0N": 1,
      "sandboxExcludedN": 8,
      "costRmb": 22.490760960000003,
      "costPerCompleted": 0.20261946810810813,
      "medianSec": 136.649507522583,
      "avgSec": 335.4801481478923,
      "toolCallAvg": 7.126126126126126,
      "turnAvg": 8.126126126126126,
      "totalTokens": 10568533,
      "evidenceWarnings": 50,
      "rank": 30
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
      "completedScore": 0.2745535714285715,
      "ruleAvg": 0.7426780446691952,
      "visualAvg": 0.5076500000000002,
      "visualN": 20,
      "textN": 113,
      "missingN": 1,
      "attributableFail0N": 7,
      "sandboxExcludedN": 0,
      "costRmb": 24.0574315,
      "costPerCompleted": 0.21289762389380532,
      "medianSec": 55.73344135284424,
      "avgSec": 66.10636717872282,
      "toolCallAvg": 3.106194690265487,
      "turnAvg": 3.743362831858407,
      "totalTokens": 15507070,
      "evidenceWarnings": 19,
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
      "completedScore": 0.2474536082474227,
      "ruleAvg": 0.8098019963999346,
      "visualAvg": 0.28172413793103457,
      "visualN": 29,
      "textN": 97,
      "missingN": 0,
      "attributableFail0N": 23,
      "sandboxExcludedN": 0,
      "costRmb": 21.26311334,
      "costPerCompleted": 0.21920735402061856,
      "medianSec": 120.01799988746643,
      "avgSec": 159.76701109679703,
      "toolCallAvg": 3.9690721649484537,
      "turnAvg": 4.896907216494846,
      "totalTokens": 11349865,
      "evidenceWarnings": 31,
      "rank": 32
    }
  ],
  "taskClasses": [
    {
      "id": "technical_system_tooling",
      "label": "Technical Tooling",
      "taskCount": 19,
      "primaryScore": 0.6328774313264551,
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
      "primaryScore": 0.5637169714034113,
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
      "id": "research_intelligence_decision",
      "label": "Research & Decision Support",
      "taskCount": 19,
      "primaryScore": 0.5221839598300535,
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
      "id": "product_design_digital_delivery",
      "label": "Product & Digital Delivery",
      "taskCount": 35,
      "primaryScore": 0.5026740028217459,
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
      "primaryScore": 0.47584852545857065,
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
      "primaryScore": 0.4650577988991296,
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
      "id": "management_reporting_org_support",
      "label": "Management Reporting",
      "taskCount": 18,
      "primaryScore": 0.41651018461078954,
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
        "taskId": "fb-296965480151789568_i0011",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.08000000000000003,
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
        "taskId": "fb-293602324708892672_i0041",
        "classId": "data_business_analysis",
        "classLabel": "Data & Business Analysis",
        "subclassName": "Data organization and validation",
        "businessTask": "",
        "primaryScore": 0.12000000000000004,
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
        "taskId": "fb-296127628337803264_i0042",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Digital deliverable design",
        "businessTask": "",
        "primaryScore": 0.15009375000000003,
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
        "taskId": "fb-301923355471237120_i0019",
        "classId": "data_business_analysis",
        "classLabel": "Data & Business Analysis",
        "subclassName": "Data organization and validation",
        "businessTask": "",
        "primaryScore": 0.18631250000000005,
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
        "taskId": "fb-305917114189914112_i0001",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.19055172413793106,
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
        "taskId": "fb-298403499081736192_i0051",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.218448275862069,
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
        "taskId": "fb-296450218512093184_i0024",
        "classId": "knowledge_document_collaboration",
        "classLabel": "Knowledge & Document Work",
        "subclassName": "Weekly report and OKR documentation",
        "businessTask": "",
        "primaryScore": 0.22516666666666674,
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
        "taskId": "fb-300327546568937472_i0010",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Product naming and architecture design",
        "businessTask": "",
        "primaryScore": 0.23087500000000005,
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
        "taskId": "fb-298403499081736192_i0043",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Slide optimization and conversion",
        "businessTask": "",
        "primaryScore": 0.23113043478260872,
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
        "taskId": "fb-293915333729767424_i0097",
        "classId": "management_reporting_org_support",
        "classLabel": "Management Reporting",
        "subclassName": "Presentation document creation",
        "businessTask": "",
        "primaryScore": 0.23806451612903232,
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
        "taskId": "fb-295193743580024832_i0010",
        "classId": "product_design_digital_delivery",
        "classLabel": "Product & Digital Delivery",
        "subclassName": "Frontend page generation",
        "businessTask": "",
        "primaryScore": 0.24681250000000005,
        "validScore": 0.34339130434782617,
        "scoreStd": 0.8160000000000002,
        "failedN": 1,
        "sandboxExcludedN": 0,
        "bestCombo": "claudecode/sonnet-4.6",
        "bestScore": 0.8160000000000002,
        "worstCombo": "deepagents/haiku-4.5",
        "worstScore": 0.010000000000000004
      },
      {
        "taskId": "fb-290482347168522240_i0068",
        "classId": "knowledge_document_collaboration",
        "classLabel": "Knowledge & Document Work",
        "subclassName": "Document revision and writing",
        "businessTask": "",
        "primaryScore": 0.25012500000000004,
        "validScore": 0.25012500000000004,
        "scoreStd": 0.8780000000000002,
        "failedN": 0,
        "sandboxExcludedN": 0,
        "bestCombo": "openclaw/haiku-4.5",
        "bestScore": 0.8780000000000002,
        "worstCombo": "openclaw/gpt-4.1-mini",
        "worstScore": 0.005000000000000002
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
        "primaryScore": 0.5539600000000001,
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
        "primaryScore": 0.5322000000000001,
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
        "primaryScore": 0.6999666666666667,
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
        "avgSec": 374.4106177806854,
        "completionRate": 1.0,
        "scorePerRmb": 0.019428780046359416,
        "reliabilityIndex": 0.8935,
        "costPerCompleted": 0.24111209647291665,
        "model": "deepseek-v4-pro",
        "rank": 15,
        "medianSec": 264.43418550491333,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.5621416666666668,
        "scorePerMinute": 0.0900842508151219,
        "combo": "deepagents/deepseek-v4-pro",
        "costRmb": 28.93345157675,
        "evidenceWarnings": 69,
        "harness": "deepagents"
      },
      {
        "avgSec": 482.7272852142652,
        "completionRate": 1.0,
        "scorePerRmb": 0.0178676569247319,
        "reliabilityIndex": 0.877,
        "costPerCompleted": 0.27308421135208333,
        "model": "deepseek-v4-pro",
        "rank": 14,
        "medianSec": 343.0557482242584,
        "harnessLabel": "Hermes",
        "primaryScore": 0.5855250000000002,
        "scorePerMinute": 0.07277711676149902,
        "combo": "hermes/deepseek-v4-pro",
        "costRmb": 32.77010536225,
        "evidenceWarnings": 82,
        "harness": "hermes"
      },
      {
        "avgSec": 398.533366934592,
        "completionRate": 0.9916666666666667,
        "scorePerRmb": 0.01474825329870522,
        "reliabilityIndex": 0.9066666666666667,
        "costPerCompleted": 0.33514864728361343,
        "model": "deepseek-v4-pro",
        "rank": 13,
        "medianSec": 315.4509677886963,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.5882000000000002,
        "scorePerMinute": 0.08855469310250301,
        "combo": "openclaw/deepseek-v4-pro",
        "costRmb": 39.88268902675,
        "evidenceWarnings": 54,
        "harness": "openclaw"
      },
      {
        "avgSec": 95.95215282601825,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.014049839661484473,
        "reliabilityIndex": 0.9288333333333333,
        "costPerCompleted": 0.15949499152542373,
        "model": "gpt-4.1-mini",
        "rank": 28,
        "medianSec": 65.59104585647583,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.26442372881355936,
        "scorePerMinute": 0.16534724090642305,
        "combo": "deepagents/gpt-4.1-mini",
        "costRmb": 18.820409,
        "evidenceWarnings": 29,
        "harness": "deepagents"
      },
      {
        "avgSec": 335.4801481478923,
        "completionRate": 0.925,
        "scorePerRmb": 0.011494402417180692,
        "reliabilityIndex": 0.811,
        "costPerCompleted": 0.20261946810810813,
        "model": "qwen3-235b-a22b",
        "rank": 30,
        "medianSec": 136.649507522583,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.2585178571428572,
        "scorePerMinute": 0.0462354375190438,
        "combo": "deepagents/qwen3-235b-a22b",
        "costRmb": 22.490760960000003,
        "evidenceWarnings": 50,
        "harness": "deepagents"
      },
      {
        "avgSec": 66.10636717872282,
        "completionRate": 0.9416666666666667,
        "scorePerRmb": 0.010651594290105327,
        "reliabilityIndex": 0.8821666666666667,
        "costPerCompleted": 0.21289762389380532,
        "model": "gpt-4.1-mini",
        "rank": 31,
        "medianSec": 55.73344135284424,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.25625000000000003,
        "scorePerMinute": 0.23257971442346392,
        "combo": "openclaw/gpt-4.1-mini",
        "costRmb": 24.0574315,
        "evidenceWarnings": 19,
        "harness": "openclaw"
      },
      {
        "avgSec": 219.56102950432722,
        "completionRate": 0.9916666666666667,
        "scorePerRmb": 0.0105346570261708,
        "reliabilityIndex": 0.9216666666666666,
        "costPerCompleted": 0.2155749729411765,
        "model": "qwen3-235b-a22b",
        "rank": 27,
        "medianSec": 162.2273554801941,
        "harnessLabel": "Hermes",
        "primaryScore": 0.27025000000000005,
        "scorePerMinute": 0.07385190366708692,
        "combo": "hermes/qwen3-235b-a22b",
        "costRmb": 25.653421780000002,
        "evidenceWarnings": 42,
        "harness": "hermes"
      },
      {
        "avgSec": 99.47463997205098,
        "completionRate": 1.0,
        "scorePerRmb": 0.009977934575222292,
        "reliabilityIndex": 0.94,
        "costPerCompleted": 0.2387351125,
        "model": "gpt-4.1-mini",
        "rank": 26,
        "medianSec": 66.36361956596375,
        "harnessLabel": "Hermes",
        "primaryScore": 0.28585000000000005,
        "scorePerMinute": 0.1724158037145835,
        "combo": "hermes/gpt-4.1-mini",
        "costRmb": 28.6482135,
        "evidenceWarnings": 36,
        "harness": "hermes"
      }
    ],
    "speed": [
      {
        "avgSec": 138.93895245393117,
        "completionRate": 1.0,
        "scorePerRmb": 0.0017286095421436844,
        "reliabilityIndex": 0.919,
        "costPerCompleted": 3.1973755519333333,
        "model": "gpt-5.5",
        "rank": 1,
        "medianSec": 117.24368071556091,
        "harnessLabel": "Codex",
        "primaryScore": 0.6632416666666667,
        "scorePerMinute": 0.28641715873879864,
        "combo": "codex/gpt-5.5",
        "costRmb": 383.685066232,
        "evidenceWarnings": 50,
        "harness": "codex"
      },
      {
        "avgSec": 60.51360693176587,
        "completionRate": 1.0,
        "scorePerRmb": 0.008328523410699807,
        "reliabilityIndex": 0.916,
        "costPerCompleted": 0.26254320416666665,
        "model": "gpt-4.1-mini",
        "rank": 29,
        "medianSec": 45.58135521411896,
        "harnessLabel": "Codex",
        "primaryScore": 0.2623916666666667,
        "scorePerMinute": 0.2601646273994559,
        "combo": "codex/gpt-4.1-mini",
        "costRmb": 31.5051845,
        "evidenceWarnings": 54,
        "harness": "codex"
      },
      {
        "avgSec": 66.10636717872282,
        "completionRate": 0.9416666666666667,
        "scorePerRmb": 0.010651594290105327,
        "reliabilityIndex": 0.8821666666666667,
        "costPerCompleted": 0.21289762389380532,
        "model": "gpt-4.1-mini",
        "rank": 31,
        "medianSec": 55.73344135284424,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.25625000000000003,
        "scorePerMinute": 0.23257971442346392,
        "combo": "openclaw/gpt-4.1-mini",
        "costRmb": 24.0574315,
        "evidenceWarnings": 19,
        "harness": "openclaw"
      },
      {
        "avgSec": 132.79287673036256,
        "completionRate": 1.0,
        "scorePerRmb": 0.004291846988833213,
        "reliabilityIndex": 0.907,
        "costPerCompleted": 0.9966247916666667,
        "model": "haiku-4.5",
        "rank": 19,
        "medianSec": 82.598623752594,
        "harnessLabel": "Claude Code",
        "primaryScore": 0.5132833333333334,
        "scorePerMinute": 0.2319175603261737,
        "combo": "claudecode/haiku-4.5",
        "costRmb": 119.594975,
        "evidenceWarnings": 52,
        "harness": "claudecode"
      },
      {
        "avgSec": 172.152513495807,
        "completionRate": 0.9666666666666667,
        "scorePerRmb": 0.0013300407482861203,
        "reliabilityIndex": 0.8921666666666667,
        "costPerCompleted": 3.978466821655172,
        "model": "gpt-5.5",
        "rank": 11,
        "medianSec": 136.7730622291565,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.6138166666666668,
        "scorePerMinute": 0.2139323978031667,
        "combo": "openclaw/gpt-5.5",
        "costRmb": 461.50215131199997,
        "evidenceWarnings": 37,
        "harness": "openclaw"
      },
      {
        "avgSec": 201.34946311328372,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.0013589689894480683,
        "reliabilityIndex": 0.8973333333333333,
        "costPerCompleted": 3.9883134174576274,
        "model": "gpt-5.5",
        "rank": 4,
        "medianSec": 137.54000389575958,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.6395593220338984,
        "scorePerMinute": 0.1905818805210525,
        "combo": "deepagents/gpt-5.5",
        "costRmb": 470.62098326,
        "evidenceWarnings": 48,
        "harness": "deepagents"
      },
      {
        "avgSec": 208.81092186535105,
        "completionRate": 0.9916666666666667,
        "scorePerRmb": 0.001180613567024025,
        "reliabilityIndex": 0.9006666666666667,
        "costPerCompleted": 4.447483303462185,
        "model": "gpt-5.5",
        "rank": 7,
        "medianSec": 166.9674093723297,
        "harnessLabel": "Hermes",
        "primaryScore": 0.6248403361344539,
        "scorePerMinute": 0.1795424292616381,
        "combo": "hermes/gpt-5.5",
        "costRmb": 529.250513112,
        "evidenceWarnings": 40,
        "harness": "hermes"
      },
      {
        "avgSec": 99.47463997205098,
        "completionRate": 1.0,
        "scorePerRmb": 0.009977934575222292,
        "reliabilityIndex": 0.94,
        "costPerCompleted": 0.2387351125,
        "model": "gpt-4.1-mini",
        "rank": 26,
        "medianSec": 66.36361956596375,
        "harnessLabel": "Hermes",
        "primaryScore": 0.28585000000000005,
        "scorePerMinute": 0.1724158037145835,
        "combo": "hermes/gpt-4.1-mini",
        "costRmb": 28.6482135,
        "evidenceWarnings": 36,
        "harness": "hermes"
      }
    ],
    "reliability": [
      {
        "avgSec": 175.82761585911115,
        "completionRate": 1.0,
        "scorePerRmb": 0.00392109712258744,
        "reliabilityIndex": 0.958,
        "costPerCompleted": 0.8603034375,
        "model": "haiku-4.5",
        "rank": 25,
        "medianSec": 145.32469582557678,
        "harnessLabel": "Hermes",
        "primaryScore": 0.40480000000000005,
        "scorePerMinute": 0.1381352973554605,
        "combo": "hermes/haiku-4.5",
        "costRmb": 103.2364125,
        "evidenceWarnings": 28,
        "harness": "hermes"
      },
      {
        "avgSec": 460.42196666790267,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.003256564496543761,
        "reliabilityIndex": 0.9438333333333333,
        "costPerCompleted": 1.200581377118644,
        "model": "sonnet-4.6",
        "rank": 21,
        "medianSec": 341.5551677942276,
        "harnessLabel": "Hermes",
        "primaryScore": 0.4613529411764707,
        "scorePerMinute": 0.0601213201683628,
        "combo": "hermes/sonnet-4.6",
        "costRmb": 141.6686025,
        "evidenceWarnings": 21,
        "harness": "hermes"
      },
      {
        "avgSec": 99.47463997205098,
        "completionRate": 1.0,
        "scorePerRmb": 0.009977934575222292,
        "reliabilityIndex": 0.94,
        "costPerCompleted": 0.2387351125,
        "model": "gpt-4.1-mini",
        "rank": 26,
        "medianSec": 66.36361956596375,
        "harnessLabel": "Hermes",
        "primaryScore": 0.28585000000000005,
        "scorePerMinute": 0.1724158037145835,
        "combo": "hermes/gpt-4.1-mini",
        "costRmb": 28.6482135,
        "evidenceWarnings": 36,
        "harness": "hermes"
      },
      {
        "avgSec": 366.1287659891581,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.0011420193512440757,
        "reliabilityIndex": 0.9333333333333332,
        "costPerCompleted": 3.2105192848305086,
        "model": "opus-4.6",
        "rank": 24,
        "medianSec": 272.3082025051117,
        "harnessLabel": "Hermes",
        "primaryScore": 0.4326440677966103,
        "scorePerMinute": 0.07090031289310196,
        "combo": "hermes/opus-4.6",
        "costRmb": 378.84127561,
        "evidenceWarnings": 22,
        "harness": "hermes"
      },
      {
        "avgSec": 95.95215282601825,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.014049839661484473,
        "reliabilityIndex": 0.9288333333333333,
        "costPerCompleted": 0.15949499152542373,
        "model": "gpt-4.1-mini",
        "rank": 28,
        "medianSec": 65.59104585647583,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.26442372881355936,
        "scorePerMinute": 0.16534724090642305,
        "combo": "deepagents/gpt-4.1-mini",
        "costRmb": 18.820409,
        "evidenceWarnings": 29,
        "harness": "deepagents"
      },
      {
        "avgSec": 219.56102950432722,
        "completionRate": 0.9916666666666667,
        "scorePerRmb": 0.0105346570261708,
        "reliabilityIndex": 0.9216666666666666,
        "costPerCompleted": 0.2155749729411765,
        "model": "qwen3-235b-a22b",
        "rank": 27,
        "medianSec": 162.2273554801941,
        "harnessLabel": "Hermes",
        "primaryScore": 0.27025000000000005,
        "scorePerMinute": 0.07385190366708692,
        "combo": "hermes/qwen3-235b-a22b",
        "costRmb": 25.653421780000002,
        "evidenceWarnings": 42,
        "harness": "hermes"
      },
      {
        "avgSec": 138.93895245393117,
        "completionRate": 1.0,
        "scorePerRmb": 0.0017286095421436844,
        "reliabilityIndex": 0.919,
        "costPerCompleted": 3.1973755519333333,
        "model": "gpt-5.5",
        "rank": 1,
        "medianSec": 117.24368071556091,
        "harnessLabel": "Codex",
        "primaryScore": 0.6632416666666667,
        "scorePerMinute": 0.28641715873879864,
        "combo": "codex/gpt-5.5",
        "costRmb": 383.685066232,
        "evidenceWarnings": 50,
        "harness": "codex"
      },
      {
        "avgSec": 288.74613988995554,
        "completionRate": 1.0,
        "scorePerRmb": 0.0008932436683746635,
        "reliabilityIndex": 0.916,
        "costPerCompleted": 5.925345978,
        "model": "opus-4.6",
        "rank": 6,
        "medianSec": 214.86611449718475,
        "harnessLabel": "Claude Code",
        "primaryScore": 0.6351333333333334,
        "scorePerMinute": 0.13197752189699713,
        "combo": "claudecode/opus-4.6",
        "costRmb": 711.0415173600001,
        "evidenceWarnings": 50,
        "harness": "claudecode"
      }
    ],
    "lowCost": [
      {
        "avgSec": 95.95215282601825,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.014049839661484473,
        "reliabilityIndex": 0.9288333333333333,
        "costPerCompleted": 0.15949499152542373,
        "model": "gpt-4.1-mini",
        "rank": 28,
        "medianSec": 65.59104585647583,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.26442372881355936,
        "scorePerMinute": 0.16534724090642305,
        "combo": "deepagents/gpt-4.1-mini",
        "costRmb": 18.820409,
        "evidenceWarnings": 29,
        "harness": "deepagents"
      },
      {
        "avgSec": 335.4801481478923,
        "completionRate": 0.925,
        "scorePerRmb": 0.011494402417180692,
        "reliabilityIndex": 0.811,
        "costPerCompleted": 0.20261946810810813,
        "model": "qwen3-235b-a22b",
        "rank": 30,
        "medianSec": 136.649507522583,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.2585178571428572,
        "scorePerMinute": 0.0462354375190438,
        "combo": "deepagents/qwen3-235b-a22b",
        "costRmb": 22.490760960000003,
        "evidenceWarnings": 50,
        "harness": "deepagents"
      },
      {
        "avgSec": 66.10636717872282,
        "completionRate": 0.9416666666666667,
        "scorePerRmb": 0.010651594290105327,
        "reliabilityIndex": 0.8821666666666667,
        "costPerCompleted": 0.21289762389380532,
        "model": "gpt-4.1-mini",
        "rank": 31,
        "medianSec": 55.73344135284424,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.25625000000000003,
        "scorePerMinute": 0.23257971442346392,
        "combo": "openclaw/gpt-4.1-mini",
        "costRmb": 24.0574315,
        "evidenceWarnings": 19,
        "harness": "openclaw"
      },
      {
        "avgSec": 219.56102950432722,
        "completionRate": 0.9916666666666667,
        "scorePerRmb": 0.0105346570261708,
        "reliabilityIndex": 0.9216666666666666,
        "costPerCompleted": 0.2155749729411765,
        "model": "qwen3-235b-a22b",
        "rank": 27,
        "medianSec": 162.2273554801941,
        "harnessLabel": "Hermes",
        "primaryScore": 0.27025000000000005,
        "scorePerMinute": 0.07385190366708692,
        "combo": "hermes/qwen3-235b-a22b",
        "costRmb": 25.653421780000002,
        "evidenceWarnings": 42,
        "harness": "hermes"
      },
      {
        "avgSec": 159.76701109679703,
        "completionRate": 0.8083333333333333,
        "scorePerRmb": 0.009407136048309285,
        "reliabilityIndex": 0.6698333333333334,
        "costPerCompleted": 0.21920735402061856,
        "model": "qwen3-235b-a22b",
        "rank": 32,
        "medianSec": 120.01799988746643,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.20002500000000004,
        "scorePerMinute": 0.0751187614865545,
        "combo": "openclaw/qwen3-235b-a22b",
        "costRmb": 21.26311334,
        "evidenceWarnings": 31,
        "harness": "openclaw"
      },
      {
        "avgSec": 99.47463997205098,
        "completionRate": 1.0,
        "scorePerRmb": 0.009977934575222292,
        "reliabilityIndex": 0.94,
        "costPerCompleted": 0.2387351125,
        "model": "gpt-4.1-mini",
        "rank": 26,
        "medianSec": 66.36361956596375,
        "harnessLabel": "Hermes",
        "primaryScore": 0.28585000000000005,
        "scorePerMinute": 0.1724158037145835,
        "combo": "hermes/gpt-4.1-mini",
        "costRmb": 28.6482135,
        "evidenceWarnings": 36,
        "harness": "hermes"
      },
      {
        "avgSec": 374.4106177806854,
        "completionRate": 1.0,
        "scorePerRmb": 0.019428780046359416,
        "reliabilityIndex": 0.8935,
        "costPerCompleted": 0.24111209647291665,
        "model": "deepseek-v4-pro",
        "rank": 15,
        "medianSec": 264.43418550491333,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.5621416666666668,
        "scorePerMinute": 0.0900842508151219,
        "combo": "deepagents/deepseek-v4-pro",
        "costRmb": 28.93345157675,
        "evidenceWarnings": 69,
        "harness": "deepagents"
      },
      {
        "avgSec": 60.51360693176587,
        "completionRate": 1.0,
        "scorePerRmb": 0.008328523410699807,
        "reliabilityIndex": 0.916,
        "costPerCompleted": 0.26254320416666665,
        "model": "gpt-4.1-mini",
        "rank": 29,
        "medianSec": 45.58135521411896,
        "harnessLabel": "Codex",
        "primaryScore": 0.2623916666666667,
        "scorePerMinute": 0.2601646273994559,
        "combo": "codex/gpt-4.1-mini",
        "costRmb": 31.5051845,
        "evidenceWarnings": 54,
        "harness": "codex"
      }
    ],
    "lowWarning": [
      {
        "avgSec": 66.10636717872282,
        "completionRate": 0.9416666666666667,
        "scorePerRmb": 0.010651594290105327,
        "reliabilityIndex": 0.8821666666666667,
        "costPerCompleted": 0.21289762389380532,
        "model": "gpt-4.1-mini",
        "rank": 31,
        "medianSec": 55.73344135284424,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.25625000000000003,
        "scorePerMinute": 0.23257971442346392,
        "combo": "openclaw/gpt-4.1-mini",
        "costRmb": 24.0574315,
        "evidenceWarnings": 19,
        "harness": "openclaw"
      },
      {
        "avgSec": 460.42196666790267,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.003256564496543761,
        "reliabilityIndex": 0.9438333333333333,
        "costPerCompleted": 1.200581377118644,
        "model": "sonnet-4.6",
        "rank": 21,
        "medianSec": 341.5551677942276,
        "harnessLabel": "Hermes",
        "primaryScore": 0.4613529411764707,
        "scorePerMinute": 0.0601213201683628,
        "combo": "hermes/sonnet-4.6",
        "costRmb": 141.6686025,
        "evidenceWarnings": 21,
        "harness": "hermes"
      },
      {
        "avgSec": 366.1287659891581,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.0011420193512440757,
        "reliabilityIndex": 0.9333333333333332,
        "costPerCompleted": 3.2105192848305086,
        "model": "opus-4.6",
        "rank": 24,
        "medianSec": 272.3082025051117,
        "harnessLabel": "Hermes",
        "primaryScore": 0.4326440677966103,
        "scorePerMinute": 0.07090031289310196,
        "combo": "hermes/opus-4.6",
        "costRmb": 378.84127561,
        "evidenceWarnings": 22,
        "harness": "hermes"
      },
      {
        "avgSec": 175.82761585911115,
        "completionRate": 1.0,
        "scorePerRmb": 0.00392109712258744,
        "reliabilityIndex": 0.958,
        "costPerCompleted": 0.8603034375,
        "model": "haiku-4.5",
        "rank": 25,
        "medianSec": 145.32469582557678,
        "harnessLabel": "Hermes",
        "primaryScore": 0.40480000000000005,
        "scorePerMinute": 0.1381352973554605,
        "combo": "hermes/haiku-4.5",
        "costRmb": 103.2364125,
        "evidenceWarnings": 28,
        "harness": "hermes"
      },
      {
        "avgSec": 95.95215282601825,
        "completionRate": 0.9833333333333333,
        "scorePerRmb": 0.014049839661484473,
        "reliabilityIndex": 0.9288333333333333,
        "costPerCompleted": 0.15949499152542373,
        "model": "gpt-4.1-mini",
        "rank": 28,
        "medianSec": 65.59104585647583,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.26442372881355936,
        "scorePerMinute": 0.16534724090642305,
        "combo": "deepagents/gpt-4.1-mini",
        "costRmb": 18.820409,
        "evidenceWarnings": 29,
        "harness": "deepagents"
      },
      {
        "avgSec": 159.76701109679703,
        "completionRate": 0.8083333333333333,
        "scorePerRmb": 0.009407136048309285,
        "reliabilityIndex": 0.6698333333333334,
        "costPerCompleted": 0.21920735402061856,
        "model": "qwen3-235b-a22b",
        "rank": 32,
        "medianSec": 120.01799988746643,
        "harnessLabel": "OpenClaw",
        "primaryScore": 0.20002500000000004,
        "scorePerMinute": 0.0751187614865545,
        "combo": "openclaw/qwen3-235b-a22b",
        "costRmb": 21.26311334,
        "evidenceWarnings": 31,
        "harness": "openclaw"
      },
      {
        "avgSec": 842.0059774625869,
        "completionRate": 0.875,
        "scorePerRmb": 0.008524921760996909,
        "reliabilityIndex": 0.758,
        "costPerCompleted": 0.7098999895238095,
        "model": "kimi-k2.6",
        "rank": 5,
        "medianSec": 462.30649971961975,
        "harnessLabel": "Hermes",
        "primaryScore": 0.6354433962264152,
        "scorePerMinute": 0.045280680653219,
        "combo": "hermes/kimi-k2.6",
        "costRmb": 74.5394989,
        "evidenceWarnings": 36,
        "harness": "hermes"
      },
      {
        "avgSec": 488.64075058477897,
        "completionRate": 0.9,
        "scorePerRmb": 0.0013166320966673689,
        "reliabilityIndex": 0.7919999999999999,
        "costPerCompleted": 4.393543305925926,
        "model": "opus-4.6",
        "rank": 8,
        "medianSec": 283.09596049785614,
        "harnessLabel": "DeepAgents",
        "primaryScore": 0.6247454545454546,
        "scorePerMinute": 0.07671224151458422,
        "combo": "deepagents/opus-4.6",
        "costRmb": 474.50267704,
        "evidenceWarnings": 36,
        "harness": "deepagents"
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
        "deepagents/gpt-4.1-mini",
        "codex/gpt-4.1-mini",
        "deepagents/qwen3-235b-a22b",
        "openclaw/gpt-4.1-mini",
        "openclaw/qwen3-235b-a22b"
      ],
      "avgCostRmb": 24.63407636857143
    },
    {
      "label": "0.30-0.45",
      "count": 4,
      "combos": [
        "openclaw/MiniMax-M3",
        "openclaw/haiku-4.5",
        "hermes/opus-4.6",
        "hermes/haiku-4.5"
      ],
      "avgCostRmb": 164.355739645
    },
    {
      "label": "0.45-0.55",
      "count": 4,
      "combos": [
        "openclaw/kimi-k2.6",
        "claudecode/haiku-4.5",
        "deepagents/haiku-4.5",
        "hermes/sonnet-4.6"
      ],
      "avgCostRmb": 124.225903525
    },
    {
      "label": "0.55-0.62",
      "count": 8,
      "combos": [
        "deepagents/kimi-k2.6",
        "openclaw/gpt-5.5",
        "openclaw/opus-4.6",
        "openclaw/deepseek-v4-pro",
        "hermes/deepseek-v4-pro",
        "deepagents/deepseek-v4-pro",
        "hermes/MiniMax-M3",
        "deepagents/MiniMax-M3"
      ],
      "avgCostRmb": 179.29016790846876
    },
    {
      "label": ">=0.62",
      "count": 9,
      "combos": [
        "codex/gpt-5.5",
        "deepagents/sonnet-4.6",
        "claudecode/sonnet-4.6",
        "deepagents/gpt-5.5",
        "hermes/kimi-k2.6",
        "claudecode/opus-4.6",
        "hermes/gpt-5.5",
        "deepagents/opus-4.6",
        "openclaw/sonnet-4.6"
      ],
      "avgCostRmb": 399.2585942948889
    }
  ],
  "harnessMetrics": [
    {
      "harness": "claudecode",
      "harnessLabel": "Claude Code",
      "comboCount": 3,
      "primaryScore": 0.601141713747646,
      "completionRate": 0.9944444444444445,
      "costPerCompleted": 3.228886005143126,
      "medianSec": 153.0773610273997,
      "warnings": 51.0
    },
    {
      "harness": "deepagents",
      "harnessLabel": "DeepAgents",
      "comboCount": 9,
      "primaryScore": 0.520553194087347,
      "completionRate": 0.9361111111111112,
      "costPerCompleted": 1.7468586944218236,
      "medianSec": 214.14460616641574,
      "warnings": 55.22222222222222
    },
    {
      "harness": "openclaw",
      "harnessLabel": "OpenClaw",
      "comboCount": 9,
      "primaryScore": 0.4762459758956498,
      "completionRate": 0.911111111111111,
      "costPerCompleted": 1.6376763103370775,
      "medianSec": 220.09676143858167,
      "warnings": 49.0
    },
    {
      "harness": "hermes",
      "harnessLabel": "Hermes",
      "comboCount": 9,
      "primaryScore": 0.47364488395774057,
      "completionRate": 0.9694444444444444,
      "costPerCompleted": 1.3145333065192057,
      "medianSec": 270.7347062163883,
      "warnings": 51.55555555555556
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
        "combo": "deepagents/sonnet-4.6",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "sonnet-4.6",
        "primaryScore": 0.6592869565217392,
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
        "combo": "claudecode/sonnet-4.6",
        "harness": "claudecode",
        "harnessLabel": "Claude Code",
        "model": "sonnet-4.6",
        "primaryScore": 0.6550084745762713,
        "rank": 3,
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
        "primaryScore": 0.6395593220338984,
        "rank": 4,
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
        "combo": "hermes/kimi-k2.6",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "kimi-k2.6",
        "primaryScore": 0.6354433962264152,
        "rank": 5,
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
        "combo": "claudecode/opus-4.6",
        "harness": "claudecode",
        "harnessLabel": "Claude Code",
        "model": "opus-4.6",
        "primaryScore": 0.6351333333333334,
        "rank": 6,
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
        "combo": "hermes/gpt-5.5",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "gpt-5.5",
        "primaryScore": 0.6248403361344539,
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
        "combo": "deepagents/opus-4.6",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "opus-4.6",
        "primaryScore": 0.6247454545454546,
        "rank": 8,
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
        "combo": "openclaw/sonnet-4.6",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "sonnet-4.6",
        "primaryScore": 0.6230333333333334,
        "rank": 9,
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
        "combo": "deepagents/kimi-k2.6",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "kimi-k2.6",
        "primaryScore": 0.6178500000000001,
        "rank": 10,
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
        "combo": "openclaw/gpt-5.5",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "gpt-5.5",
        "primaryScore": 0.6138166666666668,
        "rank": 11,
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
        "combo": "openclaw/deepseek-v4-pro",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "deepseek-v4-pro",
        "primaryScore": 0.5882000000000002,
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
        "combo": "hermes/deepseek-v4-pro",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "deepseek-v4-pro",
        "primaryScore": 0.5855250000000002,
        "rank": 14,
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
        "combo": "deepagents/deepseek-v4-pro",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "deepseek-v4-pro",
        "primaryScore": 0.5621416666666668,
        "rank": 15,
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
        "combo": "hermes/MiniMax-M3",
        "harness": "hermes",
        "harnessLabel": "Hermes",
        "model": "MiniMax-M3",
        "primaryScore": 0.5620982142857144,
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
        "combo": "deepagents/MiniMax-M3",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "MiniMax-M3",
        "primaryScore": 0.551778761061947,
        "rank": 17,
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
        "primaryScore": 0.4613529411764707,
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
        "combo": "openclaw/MiniMax-M3",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "MiniMax-M3",
        "primaryScore": 0.44706194690265494,
        "rank": 22,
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
        "combo": "openclaw/haiku-4.5",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "haiku-4.5",
        "primaryScore": 0.43661016949152553,
        "rank": 23,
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
        "primaryScore": 0.4326440677966103,
        "rank": 24,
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
        "combo": "deepagents/gpt-4.1-mini",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.26442372881355936,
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
        "combo": "codex/gpt-4.1-mini",
        "harness": "codex",
        "harnessLabel": "Codex",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.2623916666666667,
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
        "combo": "deepagents/qwen3-235b-a22b",
        "harness": "deepagents",
        "harnessLabel": "DeepAgents",
        "model": "qwen3-235b-a22b",
        "primaryScore": 0.2585178571428572,
        "rank": 30,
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
        "combo": "openclaw/gpt-4.1-mini",
        "harness": "openclaw",
        "harnessLabel": "OpenClaw",
        "model": "gpt-4.1-mini",
        "primaryScore": 0.25625000000000003,
        "rank": 31,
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
    "primaryScore": "Primary attributable-failure-zero score: text tasks use Sonnet text judge; visual tasks use Sonnet visual judge; attributable agent failures score zero; sandbox infrastructure failures are excluded.",
    "completedScore": "Average over completed judge-valid tasks.",
    "costRmb": "Agent run cost plus official primary judge costs in RMB."
  }
};
