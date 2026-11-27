# Synthetic test set, 120 nodes: all 100 networks (replicates 01-10), search-time reported model

PROTOCOL 7a: the baselines were run on all 100 networks (neutral description); the LLM methods only on replicates 01-06, so the `forge3` and `llm_rand` rows below still have 60 runs and are the same as in `recovery_syntest.md` and `recovery_syntest_budget.md`. Produced by `code/recovery.py` with the arguments of `recovery_syntest.md` and no `--max-replicate` (called from `code/paper_summaries.py`).

```
method          condition  b  runs exact  prec  recall  with_unrelated_attr  mean_terms
forge3          con        7    60  46/60  0.98  0.93      1/60              2.8
forge3          con       12    60  48/60  0.99  0.93      0/60              2.7
forge3          mis        7    60  34/60  0.92  0.83      3/60              2.6
forge3          mis       12    60  38/60  0.94  0.85      3/60              2.6
forge3          neu        7    60  40/60  0.94  0.93      6/60              2.9
forge3          neu       12    60  47/60  0.98  0.93      4/60              2.8
forge3:stage1   con        1    60   3/60  0.63  0.89      7/60              4.1
forge3:stage1   mis        1    60   2/60  0.60  0.87     21/60              4.2
forge3:stage1   neu        1    60   4/60  0.61  0.86     18/60              4.1
hill_null       neu        7   100  42/100 0.87  0.65     13/100             2.2
hill_null       neu       12   100  57/100 0.90  0.77     11/100             2.5
llm_rand        neu        7    60   6/60  0.73  0.87     20/60              3.5
llm_rand        neu       12    60  16/60  0.77  0.91     23/60              3.4
llm_rand:stage1 neu        1    60   3/60  0.61  0.86     19/60              4.1
rand_rand       neu        7   100   8/100 0.52  0.81     68/100             4.5
rand_rand       neu       12   100  15/100 0.59  0.86     63/100             4.2
random          neu        7   100  10/100 0.56  0.83     64/100             4.3
random          neu       12   100  13/100 0.62  0.89     63/100             4.2
stepwise        neu        7   100  47/100 0.97  0.59      2/100             1.8
stepwise        neu       12   100  57/100 1.00  0.64      0/100             1.9
tpe             neu        7   100  11/100 0.59  0.78     56/100             3.8
tpe             neu       12   100  24/100 0.68  0.81     43/100             3.5
```

