# Synthetic test set: mechanism recovery (PROTOCOL 7a; 120 nodes, replicates 01-06, search-time reported model)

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
hill_null       neu        7    60  23/60  0.84  0.66     10/60              2.3
hill_null       neu       12    60  31/60  0.89  0.78      8/60              2.5
rand_rand       neu        7    60   5/60  0.53  0.82     43/60              4.5
rand_rand       neu       12    60   9/60  0.58  0.85     38/60              4.2
random          neu        7    60   8/60  0.56  0.84     38/60              4.3
random          neu       12    60   9/60  0.62  0.90     38/60              4.2
stepwise        neu        7    60  26/60  0.96  0.58      2/60              1.8
stepwise        neu       12    60  33/60  1.00  0.64      0/60              1.9
tpe             neu        7    60   9/60  0.61  0.83     32/60              4.0
tpe             neu       12    60  18/60  0.68  0.84     24/60              3.6
```

## Exact recovery, Forge against each baseline on the same networks (neu description; exact McNemar test, not pre-specified)

| b | baseline | networks | both exact | only Forge | only baseline | neither | p |
|---|---|---|---|---|---|---|---|
| 7 | stepwise | 60 | 21 | 19 | 5 | 15 | 0.0066 |
| 7 | hill_null | 60 | 19 | 21 | 4 | 16 | 0.0009 |
| 7 | rand_rand | 60 | 2 | 38 | 3 | 17 | 0.0000 |
| 7 | random | 60 | 5 | 35 | 3 | 17 | 0.0000 |
| 7 | tpe | 60 | 5 | 35 | 4 | 16 | 0.0000 |
| 12 | stepwise | 60 | 32 | 15 | 1 | 12 | 0.0005 |
| 12 | hill_null | 60 | 30 | 17 | 1 | 12 | 0.0001 |
| 12 | rand_rand | 60 | 9 | 38 | 0 | 13 | 0.0000 |
| 12 | random | 60 | 7 | 40 | 2 | 11 | 0.0000 |
| 12 | tpe | 60 | 16 | 31 | 2 | 11 | 0.0000 |

## Exact recovery by generating model, b = 12

| generating model | true terms | Forge con | Forge neu | Forge mis | stepwise | hill_null | rand_rand | random | tpe |
|---|---|---|---|---|---|---|---|---|---|
| null | 1 | 6/6 | 5/6 | 4/6 | 6/6 | 6/6 | 1/6 | 0/6 | 0/6 |
| reciprocity | 2 | 6/6 | 6/6 | 6/6 | 4/6 | 5/6 | 1/6 | 2/6 | 1/6 |
| similarity | 2 | 6/6 | 6/6 | 1/6 | 6/6 | 3/6 | 3/6 | 1/6 | 4/6 |
| homophily | 2 | 5/6 | 5/6 | 5/6 | 5/6 | 5/6 | 0/6 | 0/6 | 2/6 |
| closure | 2 | 5/6 | 6/6 | 5/6 | 6/6 | 5/6 | 2/6 | 1/6 | 4/6 |
| degree | 2 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 1/6 | 3/6 | 5/6 |
| homoph_closure | 3 | 6/6 | 5/6 | 5/6 | 0/6 | 1/6 | 1/6 | 1/6 | 1/6 |
| recip_homoph_closure | 4 | 6/6 | 5/6 | 6/6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| rich_undirected | 5 | 1/6 | 3/6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 1/6 |
| rich_directed | 6 | 1/6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 1/6 | 0/6 |

# 500-node synthetic test set (5 networks per generating model, neu description only; Forge runs finished 2026-11-14)

```
method          condition  b  runs exact  prec  recall  with_unrelated_attr  mean_terms
forge3          neu        7    50  35/50  0.97  0.88      1/50              2.6
forge3          neu       12    50  43/50  1.00  0.94      0/50              2.7
forge3:stage1   neu        1    50   3/50  0.61  0.83      9/50              3.9
hill_null       neu        7    50  20/50  0.86  0.66      6/50              2.2
hill_null       neu       12    50  27/50  0.90  0.77      6/50              2.5
rand_rand       neu        7    50   2/50  0.55  0.88     34/50              4.6
rand_rand       neu       12    50   7/50  0.60  0.91     32/50              4.4
random          neu        7    50   3/50  0.52  0.83     35/50              4.6
random          neu       12    50   6/50  0.60  0.88     29/50              4.2
stepwise        neu        7    50  21/50  0.91  0.54      2/50              1.7
stepwise        neu       12    50  29/50  1.00  0.65      0/50              1.9
tpe             neu        7    50   4/50  0.60  0.81     30/50              3.9
tpe             neu       12    50  10/50  0.71  0.86     20/50              3.5
```

## Exact recovery, Forge against each baseline on the same networks (neu description; exact McNemar test, not pre-specified)

| b | baseline | networks | both exact | only Forge | only baseline | neither | p |
|---|---|---|---|---|---|---|---|
| 7 | stepwise | 50 | 18 | 17 | 3 | 12 | 0.0026 |
| 7 | hill_null | 50 | 18 | 17 | 2 | 13 | 0.0007 |
| 7 | rand_rand | 50 | 1 | 34 | 1 | 14 | 0.0000 |
| 7 | random | 50 | 2 | 33 | 1 | 14 | 0.0000 |
| 7 | tpe | 50 | 3 | 32 | 1 | 14 | 0.0000 |
| 12 | stepwise | 50 | 29 | 14 | 0 | 7 | 0.0001 |
| 12 | hill_null | 50 | 27 | 16 | 0 | 7 | 0.0000 |
| 12 | rand_rand | 50 | 7 | 36 | 0 | 7 | 0.0000 |
| 12 | random | 50 | 6 | 37 | 0 | 7 | 0.0000 |
| 12 | tpe | 50 | 10 | 33 | 0 | 7 | 0.0000 |

## Exact recovery by generating model, b = 12

| generating model | true terms | Forge neu | stepwise | hill_null | rand_rand | random | tpe |
|---|---|---|---|---|---|---|---|
| null | 1 | 5/5 | 5/5 | 5/5 | 1/5 | 0/5 | 0/5 |
| reciprocity | 2 | 5/5 | 4/5 | 5/5 | 0/5 | 0/5 | 1/5 |
| similarity | 2 | 5/5 | 5/5 | 2/5 | 0/5 | 2/5 | 2/5 |
| homophily | 2 | 5/5 | 5/5 | 5/5 | 1/5 | 1/5 | 3/5 |
| closure | 2 | 5/5 | 5/5 | 4/5 | 0/5 | 1/5 | 1/5 |
| degree | 2 | 5/5 | 5/5 | 4/5 | 0/5 | 1/5 | 0/5 |
| homoph_closure | 3 | 5/5 | 0/5 | 2/5 | 3/5 | 1/5 | 2/5 |
| recip_homoph_closure | 4 | 3/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/5 |
| rich_undirected | 5 | 5/5 | 0/5 | 0/5 | 1/5 | 0/5 | 1/5 |
| rich_directed | 6 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 |
