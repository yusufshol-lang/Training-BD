1. ###### What are the parameters that can be passed into the reset\_index?



Parameters

* level: Specifies the levels to reset. Default resets all levels.
* drop: If True, the old index is not added as a column.
* inplace: If True, make the changes in the original DataFrame object instead if returning a copy
* col\_evel: For multi-level columns, specifies which level to reset.
* col\_fill: For multi-level columns, specifies how the other levels are named.



###### 

###### 2\. Deprecated columns

Refers to a column name that uses a deprecated pandas feature. It means the feature still works now, but will stop working in a future release. Pandas is tells you to updates your code so it doesn't break later



Example;

FutureWarning: Column name X is not a valid python identifier and will be deprecated





###### 3\. why do we use vectorized instead of apply?



Pandas vector operations allow you to perform computations on entire Series or DataFrames without explicitly iterating through rows or columns. These operations leverage optimized, low-level implementations (often using NumPy) to process data efficiently, making them significantly faster than traditional Python loops or apply methods in many cases.



Vectorized Operations

What it does: Uses Pandas/NumPy’s underlying C-optimized loops.

Performance: Much faster than apply() because operations happen in compiled code. Avoids Python-level loops.

When to use: Whenever possible — for arithmetic, comparisons, string ops, etc.



Example:

import pandas as pd



df = pd.DataFrame({'a': \[1, 2, 3], 'b': \[4, 5, 6]})



df\['sum'] = df.apply(lambda row: row\['a'] + row\['b'], axis=1) # apply()



df\['sum'] = df\['a'] + df\['b']  # vectorized







