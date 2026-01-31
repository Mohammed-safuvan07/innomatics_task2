 import pandas as pd
data = pd.read_csv('C:/Users/user/Downloads/orders.csv')
data.head(10)
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian
5         6     2933            499  12-07-2023       1497.22  Annapurna Tiffins South Indian
6         7      970             35  30-05-2023        129.21      Royal Biryani North Indian
7         8      891             57  07-11-2023        269.19              Spice Mess Punjabi
8         9      364              7  05-12-2023        953.30           Ruchi Biryani Punjabi
9        10     2972            183  30-12-2023        351.41        Taste of Biryani Non-Veg

>>> data2 = pd.read_csv('C:/Users/user/Downloads/orders.csv')
>>> data2.head(10)
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian
5         6     2933            499  12-07-2023       1497.22  Annapurna Tiffins South Indian
6         7      970             35  30-05-2023        129.21      Royal Biryani North Indian
7         8      891             57  07-11-2023        269.19              Spice Mess Punjabi
8         9      364              7  05-12-2023        953.30           Ruchi Biryani Punjabi
9        10     2972            183  30-12-2023        351.41        Taste of Biryani Non-Veg

>>> data.head()
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian


>>> data_json = pd.read_json('C:/Users/user/Downloads/users.json')
>>> data_json.head()
   user_id    name       city membership
0        1  User_1    Chennai    Regular
1        2  User_2       Pune       Gold
2        3  User_3  Bangalore       Gold
3        4  User_4  Bangalore    Regular
4        5  User_5       Pune       Gold
>>> data.head()
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian
>>> import sqlite3
>>> conn = sqlite3.connect("resturant.db")
>>> cursor = conn.cursor()

>>> with open(r"C:\Users\user\Downloads\restaurants.sql", "r") as f:
...     sql_script = f.read()
...     cursor.executescript(sql_script)
... conn.commit()
... conn.close()
... print('load success')
... conn = sqlite3.connect("restaurants.db")
... tables = pd.read_sql(
...     "SELECT name FROM sqlite_master WHERE type='table'", conn
... )
... print(tables)
... conn.close()
...
KeyboardInterrupt
>>> import sqlite3
... import pandas as pd
...
... # Step 1: Connect to ONE database (same name everywhere)
... conn = sqlite3.connect("restaurant.db")
... cursor = conn.cursor()
...
... # Step 2: Load SQL file
... with open(r"C:\Users\user\Downloads\restaurants.sql", "r") as f:
...     sql_script = f.read()
...     cursor.executescript(sql_script)
...
... conn.commit()
...
... # Step 3: Check tables
... tables = pd.read_sql(
...     "SELECT name FROM sqlite_master WHERE type='table'", conn
... )
... print(tables)
...
... conn.close()
... print("Load success ✅")
...
          name
0  restaurants
Load success ✅
>>>
>>> restaurants = pd.read_sql(
...     "SELECT * FROM restaurants",
...     sqlite3.connect("restaurant.db")
... )
>>> restaurants.head()
   restaurant_id restaurant_name  cuisine  rating
0              1    Restaurant_1  Chinese     4.8
1              2    Restaurant_2   Indian     4.1
2              3    Restaurant_3  Mexican     4.3
3              4    Restaurant_4  Chinese     4.1
4              5    Restaurant_5  Chinese     4.8
>>> data.head()
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian
>>> data2.head()
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian
>>> data.head(10)
   order_id  user_id  restaurant_id  order_date  total_amount                 restaurant_name
0         1     2508            450  18-02-2023        842.97               New Foods Chinese
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian
5         6     2933            499  12-07-2023       1497.22  Annapurna Tiffins South Indian
6         7      970             35  30-05-2023        129.21      Royal Biryani North Indian
7         8      891             57  07-11-2023        269.19              Spice Mess Punjabi
8         9      364              7  05-12-2023        953.30           Ruchi Biryani Punjabi
9        10     2972            183  30-12-2023        351.41        Taste of Biryani Non-Veg
>>> data_json.head(10)
   user_id     name       city membership
0        1   User_1    Chennai    Regular
1        2   User_2       Pune       Gold
2        3   User_3  Bangalore       Gold
3        4   User_4  Bangalore    Regular
4        5   User_5       Pune       Gold
5        6   User_6       Pune       Gold
6        7   User_7    Chennai       Gold
7        8   User_8  Hyderabad    Regular
8        9   User_9  Bangalore       Gold
9       10  User_10    Chennai    Regular
>>> restaurants.head(10)
   restaurant_id restaurant_name  cuisine  rating
0              1    Restaurant_1  Chinese     4.8
1              2    Restaurant_2   Indian     4.1
2              3    Restaurant_3  Mexican     4.3
3              4    Restaurant_4  Chinese     4.1
4              5    Restaurant_5  Chinese     4.8
5              6    Restaurant_6  Chinese     4.8
6              7    Restaurant_7  Italian     3.2
7              8    Restaurant_8   Indian     4.8
8              9    Restaurant_9  Italian     3.1
9             10   Restaurant_10  Chinese     3.4
>>> orders1 = pd.merge(data,data_json,on='user_id',how='left')
>>> orders1.head()
   order_id  user_id  restaurant_id  order_date  ...                 restaurant_name       name       city membership
0         1     2508            450  18-02-2023  ...               New Foods Chinese  User_2508  Hyderabad    Regular
1         2     2693            309  18-01-2023  ...  Ruchi Curry House Multicuisine  User_2693       Pune    Regular
2         3     2084            107  15-07-2023  ...           Spice Kitchen Punjabi  User_2084    Chennai       Gold
3         4      319            224  04-10-2023  ...          Darbar Kitchen Non-Veg   User_319  Bangalore       Gold
4         5     1064            293  25-12-2023  ...       Royal Eatery South Indian  User_1064       Pune    Regular

[5 rows x 9 columns]
>>> orders1.columns
Index(['order_id', 'user_id', 'restaurant_id', 'order_date', 'total_amount',
       'restaurant_name', 'name', 'city', 'membership'],
      dtype='object')
>>> orders2 = pd.merge(data,restaurants,on='restaurant_id',how='left')
>>> orders2.head()
   order_id  user_id  restaurant_id  order_date  total_amount               restaurant_name_x restaurant_name_y  cuisine  rating
0         1     2508            450  18-02-2023        842.97               New Foods Chinese    Restaurant_450  Mexican     3.2
1         2     2693            309  18-01-2023        546.68  Ruchi Curry House Multicuisine    Restaurant_309   Indian     4.5
2         3     2084            107  15-07-2023        163.93           Spice Kitchen Punjabi    Restaurant_107  Mexican     4.0
3         4      319            224  04-10-2023       1155.97          Darbar Kitchen Non-Veg    Restaurant_224  Chinese     4.8
4         5     1064            293  25-12-2023       1321.91       Royal Eatery South Indian    Restaurant_293  Italian     3.0
>>> orders1['total_amount']
0        842.97
1        546.68
2        163.93
3       1155.97
4       1321.91
         ...
9995    1211.96
9996    1188.05
9997     979.44
9998    1105.93
9999     879.58
Name: total_amount, Length: 10000, dtype: float64
>>> # final datas
>>> order_det = pd.merge(data,data_json,on='user_id',how='left')
>>> order_det.shape
(10000, 9)
>>> final_data = pd.merge(order_det,restaurants,on='restaurant_id',how='left')
>>> final_data.shape
(10000, 12)
>>> final_data.head(10)
   order_id  user_id  restaurant_id  order_date  total_amount  ...       city membership restaurant_name_y  cuisine rating
0         1     2508            450  18-02-2023        842.97  ...  Hyderabad    Regular    Restaurant_450  Mexican    3.2
1         2     2693            309  18-01-2023        546.68  ...       Pune    Regular    Restaurant_309   Indian    4.5
2         3     2084            107  15-07-2023        163.93  ...    Chennai       Gold    Restaurant_107  Mexican    4.0
3         4      319            224  04-10-2023       1155.97  ...  Bangalore       Gold    Restaurant_224  Chinese    4.8
4         5     1064            293  25-12-2023       1321.91  ...       Pune    Regular    Restaurant_293  Italian    3.0
5         6     2933            499  12-07-2023       1497.22  ...    Chennai    Regular    Restaurant_499  Mexican    4.9
6         7      970             35  30-05-2023        129.21  ...  Bangalore    Regular     Restaurant_35  Chinese    3.9
7         8      891             57  07-11-2023        269.19  ...       Pune    Regular     Restaurant_57  Mexican    4.4
8         9      364              7  05-12-2023        953.30  ...    Chennai       Gold      Restaurant_7  Italian    3.2
9        10     2972            183  30-12-2023        351.41  ...  Bangalore    Regular    Restaurant_183  Chinese    3.7

[10 rows x 12 columns]
>>> final_data.columns
Index(['order_id', 'user_id', 'restaurant_id', 'order_date', 'total_amount',
       'restaurant_name_x', 'name', 'city', 'membership', 'restaurant_name_y',
       'cuisine', 'rating'],
      dtype='object')


>>> final_data['restaurant_name_x']
0                    New Foods Chinese
1       Ruchi Curry House Multicuisine
2                Spice Kitchen Punjabi
3               Darbar Kitchen Non-Veg
4            Royal Eatery South Indian
                     ...
9995        Royal Kitchen North Indian
9996               Darbar Cafe Punjabi
9997             Ruchi Tiffins Chinese
9998      Swagath Kitchen North Indian
9999    Classic Cafe Family Restaurant
Name: restaurant_name_x, Length: 10000, dtype: object
>>> final_data['restaurant_name_y']
0       Restaurant_450
1       Restaurant_309
2       Restaurant_107
3       Restaurant_224
4       Restaurant_293
             ...
9995    Restaurant_249
9996    Restaurant_267
9997    Restaurant_420
9998    Restaurant_492
9999    Restaurant_439
Name: restaurant_name_y, Length: 10000, dtype: object
>>> gold_member = final_data[final_data['membership']=='Gold']
>>> gold_member
      order_id  user_id  restaurant_id  order_date  total_amount  ...       city membership restaurant_name_y  cuisine rating
2            3     2084            107  15-07-2023        163.93  ...    Chennai       Gold    Restaurant_107  Mexican    4.0
3            4      319            224  04-10-2023       1155.97  ...  Bangalore       Gold    Restaurant_224  Chinese    4.8
8            9      364              7  05-12-2023        953.30  ...    Chennai       Gold      Restaurant_7  Italian    3.2
11          12      884            423  27-10-2023       1484.65  ...       Pune       Gold    Restaurant_423   Indian    3.2
13          14      364            112  24-09-2023        898.24  ...    Chennai       Gold    Restaurant_112  Chinese    3.2
...        ...      ...            ...         ...           ...  ...        ...        ...               ...      ...    ...
9993      9994     1616            198  28-04-2023        322.54  ...  Hyderabad       Gold    Restaurant_198  Mexican    4.1
9994      9995     1257            328  12-11-2023        137.96  ...  Bangalore       Gold    Restaurant_328  Mexican    4.6
9995      9996     2528            249  21-05-2023       1211.96  ...  Hyderabad       Gold    Restaurant_249  Italian    4.7
9997      9998      522            420  11-11-2023        979.44  ...  Bangalore       Gold    Restaurant_420  Italian    4.0
9998      9999      319            492  08-09-2023       1105.93  ...  Bangalore       Gold    Restaurant_492  Italian    4.0

[4987 rows x 12 columns]

>>> final_data.duplicated()
0       False
1       False
2       False
3       False
4       False
        ...
9995    False
9996    False
9997    False
9998    False
9999    False
Length: 10000, dtype: bool
>>> final_data.duplicated().sum()
np.int64(0)
>>> final_data.duplicated().count()
np.int64(10000)
>>> city_revenue = gold_member.groupby('city')['total_amount'].sum().reset_index()
>>> city_revenue
        city  total_amount
0  Bangalore     994702.59
1    Chennai    1080909.79
2  Hyderabad     896740.19
3       Pune    1003012.32
>>> city_revenue = city_revenue.sort_values(by='total_amount', ascending=False)
>>> city_revenue
        city  total_amount
1    Chennai    1080909.79
3       Pune    1003012.32
0  Bangalore     994702.59
2  Hyderabad     896740.19
>>> final_data.duplicated().sum()
np.int64(0)
>>> avg_order_value = final_data.groupby('cuisine')['total_amount'].mean().reset_index()
>>> avg_order_value = avg_order_value.sort_values(by='total_amount', ascending=False)
>>> avg_order_value
   cuisine  total_amount
3  Mexican    808.021344
2  Italian    799.448578
1   Indian    798.466011
0  Chinese    798.389020
>>> avg_order_value = final_data.groupby('cuisine')['total_amount'].median().reset_index()
>>> avg_order_value = avg_order_value.sort_values(by='total_amount', ascending=False)
>>> avg_order_value
   cuisine  total_amount
2  Italian       816.160
3  Mexican       809.350
0  Chinese       804.185
1   Indian       801.070
>>> user_total = final_data('user_id') ['total_amount'].sum()
Traceback (most recent call last):
  File "<python-input-61>", line 1, in <module>
    user_total = final_data('user_id') ['total_amount'].sum()
                 ~~~~~~~~~~^^^^^^^^^^^
TypeError: 'DataFrame' object is not callable
>>> user_total = final_data.group_by('user_id') ['total_amount'].sum()
Traceback (most recent call last):
  File "<python-input-62>", line 1, in <module>
    user_total = final_data.group_by('user_id') ['total_amount'].sum()
                 ^^^^^^^^^^^^^^^^^^^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\generic.py", line 6318, in __getattr__
    return object.__getattribute__(self, name)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
AttributeError: 'DataFrame' object has no attribute 'group_by'. Did you mean: 'groupby'?
>>> final_data
      order_id  user_id  restaurant_id  order_date  total_amount  ...       city membership restaurant_name_y  cuisine rating
0            1     2508            450  18-02-2023        842.97  ...  Hyderabad    Regular    Restaurant_450  Mexican    3.2
1            2     2693            309  18-01-2023        546.68  ...       Pune    Regular    Restaurant_309   Indian    4.5
2            3     2084            107  15-07-2023        163.93  ...    Chennai       Gold    Restaurant_107  Mexican    4.0
3            4      319            224  04-10-2023       1155.97  ...  Bangalore       Gold    Restaurant_224  Chinese    4.8
4            5     1064            293  25-12-2023       1321.91  ...       Pune    Regular    Restaurant_293  Italian    3.0
...        ...      ...            ...         ...           ...  ...        ...        ...               ...      ...    ...
9995      9996     2528            249  21-05-2023       1211.96  ...  Hyderabad       Gold    Restaurant_249  Italian    4.7
9996      9997     2867            267  06-08-2023       1188.05  ...  Bangalore    Regular    Restaurant_267  Chinese    4.2
9997      9998      522            420  11-11-2023        979.44  ...  Bangalore       Gold    Restaurant_420  Italian    4.0
9998      9999      319            492  08-09-2023       1105.93  ...  Bangalore       Gold    Restaurant_492  Italian    4.0
9999     10000      457            439  21-10-2023        879.58  ...    Chennai    Regular    Restaurant_439  Mexican    3.1

[10000 rows x 12 columns]
>>> user_total = final_data.groupby('user_id') ['total_amount'].sum()
>>> user_total
user_id
1       1289.66
2       7564.12
3       1839.51
4       3741.16
5       5742.88
         ...
2996    1533.54
2997    5310.32
2998    4241.47
2999     643.89
3000    2226.63
Name: total_amount, Length: 2883, dtype: float64
>>> high_value_users = user_total[user_total['total_amount'] > 1000]
Traceback (most recent call last):
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3812, in get_loc
    return self._engine.get_loc(casted_key)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 167, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 175, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index_class_helper.pxi", line 70, in pandas._libs.index.Int64Engine._check_type
KeyError: 'total_amount'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<python-input-66>", line 1, in <module>
    high_value_users = user_total[user_total['total_amount'] > 1000]
                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\series.py", line 1130, in __getitem__
    return self._get_value(key)
           ~~~~~~~~~~~~~~~^^^^^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\series.py", line 1246, in _get_value
    loc = self.index.get_loc(label)
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3819, in get_loc
    raise KeyError(key) from err
KeyError: 'total_amount'
>>> user_total = final_data.groupby('user_id')['total_amount'].sum().reset_index()
>>> high_value_users = user_total[user_total['total_amount'] > 1000]
>>> high_value_users
      user_id  total_amount
0           1       1289.66
1           2       7564.12
2           3       1839.51
3           4       3741.16
4           5       5742.88
...       ...           ...
2877     2995       2472.66
2878     2996       1533.54
2879     2997       5310.32
2880     2998       4241.47
2882     3000       2226.63

[2544 rows x 2 columns]
>>> num_users = high_value_users['user_id'].nunique()
>>> num_users
2544
>>> rating_revenue = final_data.groupby('rating_range')['total_amount'].sum().reset_index()
Traceback (most recent call last):
  File "<python-input-72>", line 1, in <module>
    rating_revenue = final_data.groupby('rating_range')['total_amount'].sum().reset_index()
                     ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\frame.py", line 9190, in groupby
    return DataFrameGroupBy(
        obj=self,
    ...<7 lines>...
        dropna=dropna,
    )
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\groupby\groupby.py", line 1330, in __init__
    grouper, exclusions, obj = get_grouper(
                               ~~~~~~~~~~~^
        obj,
        ^^^^
    ...<5 lines>...
        dropna=self.dropna,
        ^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\groupby\grouper.py", line 1043, in get_grouper
    raise KeyError(gpr)
KeyError: 'rating_range'
>>> rating_revenue = final_data.groupby('rating')['total_amount'].sum().reset_index()
>>> rating_revenue
    rating  total_amount
0      3.0     255018.13
1      3.1     443863.92
2      3.2     490913.01
3      3.3     288212.80
4      3.4     339942.79
5      3.5     318822.05
6      3.6     264193.94
7      3.7     368173.17
8      3.8     466878.69
9      3.9     299987.19
10     4.0     318261.42
11     4.1     380850.85
12     4.2     423185.06
13     4.3     330966.42
14     4.4     346276.90
15     4.5     479047.03
16     4.6     495867.97
17     4.7     416301.51
18     4.8     657707.71
19     4.9     467467.09
20     5.0     159686.47
>>> rating_revenue = rating_revenue.sort_values(by='total_amount', ascending=False)
>>> rating_revenue
    rating  total_amount
18     4.8     657707.71
16     4.6     495867.97
2      3.2     490913.01
15     4.5     479047.03
19     4.9     467467.09
8      3.8     466878.69
1      3.1     443863.92
12     4.2     423185.06
17     4.7     416301.51
11     4.1     380850.85
7      3.7     368173.17
14     4.4     346276.90
4      3.4     339942.79
13     4.3     330966.42
5      3.5     318822.05
10     4.0     318261.42
9      3.9     299987.19
3      3.3     288212.80
6      3.6     264193.94
0      3.0     255018.13
20     5.0     159686.47
>>> rating_revenue = final_data.groupby('rating')['total_amount'].mean().reset_index()
>>> rating_revenue = rating_revenue.sort_values(by='total_amount', ascending=False)
>>> rating_revenue
    rating  total_amount
6      3.6    846.775449
8      3.8    830.745000
12     4.2    826.533320
14     4.4    820.561374
16     4.6    819.616479
2      3.2    819.554274
10     4.0    813.967826
1      3.1    809.970657
13     4.3    809.208851
5      3.5    805.106187
17     4.7    803.670869
15     4.5    795.759186
18     4.8    791.465355
7      3.7    790.071180
3      3.3    785.320981
11     4.1    783.643724
4      3.4    776.125091
9      3.9    775.160698
0      3.0    770.447523
19     4.9    768.860345
20     5.0    760.411762
>>> gold_members = final_data[final_data['membership'] == 'Gold']
>>> avg_order_city = gold_members.groupby('city')['total_amount'].mean().reset_index()
>>> avg_order_city
        city  total_amount
0  Bangalore    793.223756
1    Chennai    808.459080
2  Hyderabad    806.421034
3       Pune    781.162243
>>> avg_order_city = avg_order_city.sort_values(by='total_amount', ascending=False)
... print(avg_order_city)
...
        city  total_amount
1    Chennai    808.459080
2  Hyderabad    806.421034
0  Bangalore    793.223756
3       Pune    781.162243
>>> total_orders = final_data.shape[0]  # total rows = total orders
>>> total_orders
10000
>>> gold_orders = final_data[final_data['membership'] == 'Gold'].shape[0]
>>> gold_orders
4987
>>> percentage_gold = round((gold_orders / total_orders) * 100)
>>> percentage_gold
50
>>> final_data['restaurant_name_y'].unique
<bound method Series.unique of 0       Restaurant_450
1       Restaurant_309
2       Restaurant_107
3       Restaurant_224
4       Restaurant_293
             ...
9995    Restaurant_249
9996    Restaurant_267
9997    Restaurant_420
9998    Restaurant_492
9999    Restaurant_439
Name: restaurant_name_y, Length: 10000, dtype: object>
>>> final_data['restaurant_name_x'].unique
<bound method Series.unique of 0                    New Foods Chinese
1       Ruchi Curry House Multicuisine
2                Spice Kitchen Punjabi
3               Darbar Kitchen Non-Veg
4            Royal Eatery South Indian
                     ...
9995        Royal Kitchen North Indian
9996               Darbar Cafe Punjabi
9997             Ruchi Tiffins Chinese
9998      Swagath Kitchen North Indian
9999    Classic Cafe Family Restaurant
Name: restaurant_name_x, Length: 10000, dtype: object>
>>> restaurant_stats = final_data.groupby('restaurant_name_x')['total_amount'].agg(
...     total_orders='count',
...     avg_order_value='mean'
... ).reset_index()
...
...
>>> restaurant_stats
                      restaurant_name_x  total_orders  avg_order_value
0        Amma Biryani Family Restaurant            45       799.941556
1             Amma Biryani North Indian            57       774.900526
2             Amma Biryani South Indian            15       708.708667
3                     Amma Cafe Non-Veg            24       736.174583
4                Amma Cafe North Indian            11       667.979091
..                                  ...           ...              ...
428                 Udupi Mess Pure Veg            22       768.489091
429  Udupi Restaurant Family Restaurant            19       796.961053
430           Udupi Restaurant Pure Veg            10       895.619000
431       Udupi Restaurant South Indian            18       828.162778
432               Udupi Tiffins Punjabi            27       914.233704

[433 rows x 3 columns]
>>> small_restaurants = restaurant_stats[restaurant_stats['total_orders'] < 20]
>>> small_restaurants
                      restaurant_name_x  total_orders  avg_order_value
2             Amma Biryani South Indian            15       708.708667
4                Amma Cafe North Indian            11       667.979091
5                    Amma Cafe Pure Veg            17       839.633529
7    Amma Curry House Family Restaurant            18       821.800556
11      Amma Delights Family Restaurant            17       761.249412
..                                  ...           ...              ...
426        Udupi Mess Family Restaurant            16       831.023125
427             Udupi Mess North Indian            16       898.528125
429  Udupi Restaurant Family Restaurant            19       796.961053
430           Udupi Restaurant Pure Veg            10       895.619000
431       Udupi Restaurant South Indian            18       828.162778

[170 rows x 3 columns]
>>> top_restaurant = small_restaurants.sort_values(by='avg_order_value', ascending=False)
...
... print(top_restaurant)
...
...
                     restaurant_name_x  total_orders  avg_order_value
173           Hotel Dhaba Multicuisine            13      1040.222308
354                   Sri Mess Punjabi            12      1029.180833
236              Ruchi Biryani Punjabi            16      1002.140625
343              Sri Delights Pure Veg            18       989.467222
88   Classic Kitchen Family Restaurant            19       973.167895
..                                 ...           ...              ...
64           Annapurna Tiffins Punjabi            19       621.828947
126             Darbar Tiffins Non-Veg            18       596.815556
122          Darbar Restaurant Punjabi            14       589.972857
333             Spice Tiffins Pure Veg            15       578.578667
263                 Ruchi Mess Punjabi            17       572.686471

[170 rows x 3 columns]
>>> restaurant_stats = final_data.groupby('restaurant_name_y')['total_amount'].agg(
...     total_orders='count',
...     avg_order_value='mean'
... ).reset_index()
>>> small_restaurants = restaurant_stats[restaurant_stats['total_orders'] < 20]
>>> top_restaurant = small_restaurants.sort_values(by='avg_order_value', ascending=False)
>>> top_restaurant
    restaurant_name_y  total_orders  avg_order_value
216    Restaurant_294            13      1040.222308
181    Restaurant_262            18      1029.473333
475     Restaurant_77            12      1029.180833
104    Restaurant_193            15      1026.306667
467      Restaurant_7            16      1002.140625
..                ...           ...              ...
94     Restaurant_184            19       621.828947
442    Restaurant_498            18       596.815556
103    Restaurant_192            14       589.972857
255    Restaurant_329            15       578.578667
224    Restaurant_300            17       572.686471

[241 rows x 3 columns]
>>> final_data.columns
Index(['order_id', 'user_id', 'restaurant_id', 'order_date', 'total_amount',
       'restaurant_name_x', 'name', 'city', 'membership', 'restaurant_name_y',
       'cuisine', 'rating'],
      dtype='object')
>>> final_data['name']
0       User_2508
1       User_2693
2       User_2084
3        User_319
4       User_1064
          ...
9995    User_2528
9996    User_2867
9997     User_522
9998     User_319
9999     User_457
Name: name, Length: 10000, dtype: object
>>> top_restaurant.head(20)
    restaurant_name_y  total_orders  avg_order_value
216    Restaurant_294            13      1040.222308
181    Restaurant_262            18      1029.473333
475     Restaurant_77            12      1029.180833
104    Restaurant_193            15      1026.306667
467      Restaurant_7            16      1002.140625
220    Restaurant_298            15       989.822000
452     Restaurant_56            18       989.467222
40     Restaurant_135            18       988.702222
271    Restaurant_343            17       986.026471
237    Restaurant_312            14       982.730000
68     Restaurant_160            15       977.836000
312    Restaurant_380            19       973.167895
396    Restaurant_456            18       973.125556
21     Restaurant_118            18       965.299444
65     Restaurant_158            13       964.577692
305    Restaurant_374            17       954.512353
99     Restaurant_189            14       954.045714
290    Restaurant_360            10       948.220000
249    Restaurant_323            18       942.272778
88     Restaurant_179            18       941.889444
>>>
KeyboardInterrupt
>>> restaurant_stats = final_data.groupby('restaurant_name_x')['total_amount'].agg(
... ...     total_orders='count',
... ...     avg_order_value='mean'
... ... ).reset_index()
...
  File "<python-input-104>", line 2
    ...     total_orders='count',
    ^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> restaurant_stats = final_data.groupby('restaurant_name_x')['total_amount'].agg(
... ...     total_orders='count',
... ...     avg_order_value='mean'
... ... ).reset_index()
...
  File "<python-input-105>", line 2
    ...     total_orders='count',
    ^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> restaurant_stats = final_data.groupby('restaurant_name_x')['total_amount'].agg(
...     total_orders='count',
...     avg_order_value='mean'
... ).reset_index()
...
>>>
>>> small_restaurants = restaurant_stats[restaurant_stats['total_orders'] < 20]
>>> top_restaurant = small_restaurants.sort_values(by='avg_order_value', ascending=False)
>>> top_restaurant.shape
(170, 3)
>>> top_restaurant.head(30)
                         restaurant_name_x  total_orders  avg_order_value
173               Hotel Dhaba Multicuisine            13      1040.222308
354                       Sri Mess Punjabi            12      1029.180833
236                  Ruchi Biryani Punjabi            16      1002.140625
343                  Sri Delights Pure Veg            18       989.467222
88       Classic Kitchen Family Restaurant            19       973.167895
172                    Hotel Dhaba Chinese            18       973.125556
28                      Amma Mess Pure Veg            18       965.299444
161                 Hotel Biryani Pure Veg            13       964.577692
41      Annapurna Curry House Multicuisine            17       954.512353
405  Taste of Restaurant Family Restaurant            10       948.220000
403                  Taste of Mess Chinese            18       942.272778
352                    Sri Kitchen Punjabi            16       941.330625
250                    Ruchi Dhaba Non-Veg            16       940.719375
338                  Sri Cafe North Indian            18       934.931667
423             Udupi Kitchen Multicuisine            18       927.130556
147                Grand Mess North Indian            14       924.427857
148                     Grand Mess Punjabi            19       918.806842
129                      Grand Cafe Andhra            18       918.166667
342                   Sri Delights Non-Veg            16       917.500625
375                  Swagath Foods Chinese            17       914.952941
189                  New Cafe North Indian            14       914.830714
235                 Royal Tiffins Pure Veg            16       906.815625
368          Swagath Delights Multicuisine            15       902.092000
273               Sai Biryani South Indian            16       901.094375
13                      Amma Dhaba Non-Veg            17       900.883529
427                Udupi Mess North Indian            16       898.528125
430              Udupi Restaurant Pure Veg            10       895.619000
141                   Grand Eatery Non-Veg            19       895.528947
408             Udupi Biryani South Indian            13       894.396923
397            Taste of Dhaba South Indian            15       892.346667
>>> top_restaurant_1 = top_restaurant[top_restaurant['restaurant_name_x']== 'Grand Cafe Punjabi']
>>> top_restaurant_1
Empty DataFrame
Columns: [restaurant_name_x, total_orders, avg_order_value]
Index: []
>>> options = [
...     "Grand Cafe Punjabi",
...     "Grand Restaurant South Indian",
...     "Ruchi Mess Multicuisine",
...     "Ruchi Foods Chinese"
... ]
>>> filtered_restaurants = small_restaurants[small_restaurants['restaurant_name_y'].isin(options)]
Traceback (most recent call last):
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3812, in get_loc
    return self._engine.get_loc(casted_key)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 167, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 196, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7088, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7096, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'restaurant_name_y'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<python-input-115>", line 1, in <module>
    filtered_restaurants = small_restaurants[small_restaurants['restaurant_name_y'].isin(options)]
                                             ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\frame.py", line 4107, in __getitem__
    indexer = self.columns.get_loc(key)
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3819, in get_loc
    raise KeyError(key) from err
KeyError: 'restaurant_name_y'
>>> filtered_restaurants = small_restaurants[small_restaurants['restaurant_name_x'].isin(options)]
>>> top_restaurant = filtered_restaurants.sort_values(by='avg_order_value', ascending=False)
>>> top_restaurant
       restaurant_name_x  total_orders  avg_order_value
254  Ruchi Foods Chinese            19       686.603158
>>> restaurant_stats = final_data.groupby('restaurant_name_x')['total_amount'].agg(
... ...     total_orders='count',
... ...     avg_order_value='mean'
... ... ).reset_index()
...
  File "<python-input-119>", line 2
    ...     total_orders='count',
    ^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> restaurant_stats = final_data.groupby('restaurant_name_y')['total_amount'].agg(
...     total_orders='count',
...     avg_order_value='mean'
... ).reset_index()
...
>>>
>>> small_restaurants1 = restaurant_stats[restaurant_stats['total_orders'] < 20]
>>> top_restaurant1 = small_restaurants1.sort_values(by='avg_order_value', ascending=False)
>>> top_restaurant1 = small_restaurants1.sort_values(by='avg_order_value', ascending=True)
>>> top_restaurant1
    restaurant_name_y  total_orders  avg_order_value
224    Restaurant_300            17       572.686471
255    Restaurant_329            15       578.578667
103    Restaurant_192            14       589.972857
442    Restaurant_498            18       596.815556
94     Restaurant_184            19       621.828947
..                ...           ...              ...
467      Restaurant_7            16      1002.140625
104    Restaurant_193            15      1026.306667
475     Restaurant_77            12      1029.180833
181    Restaurant_262            18      1029.473333
216    Restaurant_294            13      1040.222308

[241 rows x 3 columns]
>>> restaurant_stats = final_data.groupby('restaurant_name_x')['total_amount'].agg(
...     total_orders='count',
...     avg_order_value='mean'
... ).reset_index()
>>> small_restaurants1 = restaurant_stats[restaurant_stats['total_orders'] < 20]
>>> top_restaurant1 = small_restaurants1.sort_values(by='avg_order_value', ascending=True)
>>> top_restaurant1
                     restaurant_name_x  total_orders  avg_order_value
263                 Ruchi Mess Punjabi            17       572.686471
333             Spice Tiffins Pure Veg            15       578.578667
122          Darbar Restaurant Punjabi            14       589.972857
126             Darbar Tiffins Non-Veg            18       596.815556
64           Annapurna Tiffins Punjabi            19       621.828947
..                                 ...           ...              ...
88   Classic Kitchen Family Restaurant            19       973.167895
343              Sri Delights Pure Veg            18       989.467222
236              Ruchi Biryani Punjabi            16      1002.140625
354                   Sri Mess Punjabi            12      1029.180833
173           Hotel Dhaba Multicuisine            13      1040.222308

[170 rows x 3 columns]
>>> top_restaurant1.head(50)
                        restaurant_name_x  total_orders  avg_order_value
263                    Ruchi Mess Punjabi            17       572.686471
333                Spice Tiffins Pure Veg            15       578.578667
122             Darbar Restaurant Punjabi            14       589.972857
126                Darbar Tiffins Non-Veg            18       596.815556
64              Annapurna Tiffins Punjabi            19       621.828947
401    Taste of Kitchen Family Restaurant            19       625.084211
281          Sai Curry House South Indian            19       627.987368
145                    Grand Mess Chinese            13       649.244615
278          Sai Curry House Multicuisine            13       653.584615
290                     Sai Eatery Andhra            18       663.639444
43         Annapurna Curry House Pure Veg            17       664.400000
4                  Amma Cafe North Indian            11       667.979091
369              Swagath Delights Punjabi            14       675.535000
77     Classic Delights Family Restaurant            19       681.645789
100  Darbar Curry House Family Restaurant            18       682.011667
284                  Sai Delights Non-Veg            17       683.424118
410              Udupi Curry House Andhra            15       684.837333
184                 Hotel Tiffins Punjabi            19       684.908421
254                   Ruchi Foods Chinese            19       686.603158
382                 Swagath Mess Pure Veg            19       687.399474
245            Ruchi Curry House Pure Veg            19       687.507368
328              Spice Restaurant Non-Veg            16       691.738125
255         Ruchi Foods Family Restaurant            16       693.535625
32              Amma Tiffins South Indian            16       693.845000
280               Sai Curry House Punjabi            13       694.046923
109            Darbar Eatery North Indian            19       695.566842
322                 Spice Kitchen Punjabi            18       697.815000
355                 Sri Restaurant Andhra            12       698.043333
186                    New Biryani Andhra            19       701.099474
311              Spice Curry House Andhra            15       706.903333
2               Amma Biryani South Indian            15       708.708667
329                 Spice Tiffins Chinese            19       709.635789
293           Sai Foods Family Restaurant            18       717.700556
265         Ruchi Restaurant South Indian            16       718.878125
99              Darbar Curry House Andhra            16       719.106250
157                 Grand Tiffins Non-Veg            17       725.176471
306            Spice Biryani Multicuisine            19       727.221053
216             Royal Curry House Non-Veg            17       733.637647
23                  Amma Kitchen Pure Veg            17       736.887059
303           Sai Restaurant South Indian            18       738.897778
62              Annapurna Tiffins Chinese            13       739.256154
34    Annapurna Biryani Family Restaurant            17       740.963529
268                 Ruchi Tiffins Non-Veg            13       742.659231
359               Swagath Biryani Non-Veg            19       747.228421
63         Annapurna Tiffins North Indian            18       749.777778
97                    Darbar Cafe Punjabi            19       750.975263
201                     New Foods Chinese            18       753.540000
224       Royal Kitchen Family Restaurant            16       755.233125
312             Spice Curry House Chinese            16       756.090000
226            Royal Kitchen South Indian            14       756.717143
>>> top_restaurant1.shape
(170, 3)
>>> top_restaurant1.head(170)
                     restaurant_name_x  total_orders  avg_order_value
263                 Ruchi Mess Punjabi            17       572.686471
333             Spice Tiffins Pure Veg            15       578.578667
122          Darbar Restaurant Punjabi            14       589.972857
126             Darbar Tiffins Non-Veg            18       596.815556
64           Annapurna Tiffins Punjabi            19       621.828947
..                                 ...           ...              ...
88   Classic Kitchen Family Restaurant            19       973.167895
343              Sri Delights Pure Veg            18       989.467222
236              Ruchi Biryani Punjabi            16      1002.140625
354                   Sri Mess Punjabi            12      1029.180833
173           Hotel Dhaba Multicuisine            13      1040.222308

[170 rows x 3 columns]
>>> combo_revenue = final_data.groupby(
...     ['membership', 'cuisine']
... )['total_amount'].sum().reset_index()
...
>>> options = [
...     ('Gold', 'Indian'),
...     ('Gold', 'Italian'),
...     ('Regular', 'Indian'),
...     ('Regular', 'Chinese')
... ]
...
... filtered_combo = combo_revenue[
...     combo_revenue[['membership', 'cuisine']]
...     .apply(tuple, axis=1)
...     .isin(options)
... ]
...
>>> filtered_combo = filtered_combo.sort_values(
...     by='total_amount', ascending=False
... )
>>> filtered_combo
  membership  cuisine  total_amount
2       Gold  Italian    1005779.05
5    Regular   Indian     992100.27
1       Gold   Indian     979312.31
4    Regular  Chinese     952790.91
>>> final_data.columns
Index(['order_id', 'user_id', 'restaurant_id', 'order_date', 'total_amount',
       'restaurant_name_x', 'name', 'city', 'membership', 'restaurant_name_y',
       'cuisine', 'rating'],
      dtype='object')
>>> final_data['order_date'] = pd.to_datetime(final_data['order_date'], format='%d-%m-%Y')
>>> final_data['quarter'] = final_data['order_date'].dt.to_period('Q')
>>> quarter_revenue = final_data.groupby('quarter')['total_amount'].sum().reset_index()
>>> quarter_revenue = quarter_revenue.sort_values(by='total_amount', ascending=False)
>>> quarter_revenue
  quarter  total_amount
2  2023Q3    2037385.10
3  2023Q4    2018263.66
0  2023Q1    1993425.14
1  2023Q2    1945348.72
4  2024Q1      17201.50
>>> options = [
...     "Grand Cafe Punjabi",
...     "Grand Restaurant South Indian",
...     "Ruchi Mess Multicuisine",
...     "Ruchi Foods Chinese"
... ]
...
... filtered = small_restaurants[
...     small_restaurants['restaurant_name_y'].isin(options)
... ]
...
Traceback (most recent call last):
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3812, in get_loc
    return self._engine.get_loc(casted_key)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "pandas/_libs/index.pyx", line 167, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 196, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7088, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7096, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'restaurant_name_y'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<python-input-143>", line 9, in <module>
    small_restaurants['restaurant_name_y'].isin(options)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\frame.py", line 4107, in __getitem__
    indexer = self.columns.get_loc(key)
  File "C:\Users\user\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3819, in get_loc
    raise KeyError(key) from err
KeyError: 'restaurant_name_y'
>>> options = [
...     "Grand Cafe Punjabi",
...     "Grand Restaurant South Indian",
...     "Ruchi Mess Multicuisine",
...     "Ruchi Foods Chinese"
... ]
...
... filtered = small_restaurants[
...     small_restaurants['restaurant_name_x'].isin(options)
... ]
...
>>> answer = filtered.sort_values(
...     by='avg_order_value', ascending=False
... )
>>> answer
       restaurant_name_x  total_orders  avg_order_value
254  Ruchi Foods Chinese            19       686.603158
>>> restaurants_count = final_data.groupby('cuisine')['restaurant_id'].nunique().reset_index()
>>> restaurants_count
   cuisine  restaurant_id
0  Chinese            120
1   Indian            126
2  Italian            126
3  Mexican            128
>>> restaurants_count.columns = ['cuisine', 'num_restaurants']
>>> restaurants_count
   cuisine  num_restaurants
0  Chinese              120
1   Indian              126
2  Italian              126
3  Mexican              128
>>> revenue_by_cuisine = final_data.groupby('cuisine')['total_amount'].sum().reset_index()
>>> revenue_by_cuisine.columns = ['cuisine', 'total_revenue']
>>> revenue_by_cuisine
   cuisine  total_revenue
0  Chinese     1930504.65
1   Indian     1971412.58
2  Italian     2024203.80
3  Mexican     2085503.09
>>> cuisine_stats = pd.merge(restaurants_count, revenue_by_cuisine, on='cuisine')
... cuisine_stats
...
   cuisine  num_restaurants  total_revenue
0  Chinese              120     1930504.65
1   Indian              126     1971412.58
2  Italian              126     2024203.80
3  Mexican              128     2085503.09
>>> gold_orders = final_data[final_data['membership'] == 'Gold']
>>> gold_orders
      order_id  user_id  restaurant_id order_date  total_amount               restaurant_name_x  ...       city membership restaurant_name_y  cuisine rating  quarter
2            3     2084            107 2023-07-15        163.93           Spice Kitchen Punjabi  ...    Chennai       Gold    Restaurant_107  Mexican    4.0   2023Q3
3            4      319            224 2023-10-04       1155.97          Darbar Kitchen Non-Veg  ...  Bangalore       Gold    Restaurant_224  Chinese    4.8   2023Q4
8            9      364              7 2023-12-05        953.30           Ruchi Biryani Punjabi  ...    Chennai       Gold      Restaurant_7  Italian    3.2   2023Q4
11          12      884            423 2023-10-27       1484.65      Royal Tiffins Multicuisine  ...       Pune       Gold    Restaurant_423   Indian    3.2   2023Q4
13          14      364            112 2023-09-24        898.24              Grand Cafe Punjabi  ...    Chennai       Gold    Restaurant_112  Chinese    3.2   2023Q3
...        ...      ...            ...        ...           ...                             ...  ...        ...        ...               ...      ...    ...      ...
9993      9994     1616            198 2023-04-28        322.54  Annapurna Tiffins North Indian  ...  Hyderabad       Gold    Restaurant_198  Mexican    4.1   2023Q2
9994      9995     1257            328 2023-11-12        137.96        Ruchi Curry House Andhra  ...  Bangalore       Gold    Restaurant_328  Mexican    4.6   2023Q4
9995      9996     2528            249 2023-05-21       1211.96      Royal Kitchen North Indian  ...  Hyderabad       Gold    Restaurant_249  Italian    4.7   2023Q2
9997      9998      522            420 2023-11-11        979.44           Ruchi Tiffins Chinese  ...  Bangalore       Gold    Restaurant_420  Italian    4.0   2023Q4
9998      9999      319            492 2023-09-08       1105.93    Swagath Kitchen North Indian  ...  Bangalore       Gold    Restaurant_492  Italian    4.0   2023Q3

[4987 rows x 13 columns]
>>> gold_orders.shape
(4987, 13)
>>> final_data.shape
(10000, 13)
>>> final_data[final_data['membership'] == 'Gold'].shape[0]
4987
>>> hyderabad_orders = final_data[final_data['city'] == 'Hyderabad']
>>> total_revenue_hyd = hyderabad_orders['total_amount'].sum()
>>> total_revenue_hyd
np.float64(1889366.58)
>>> round(total_revenue_hyd)
1889367
>>> distinct_users = final_data['user_id'].nunique()
>>> distinct_users
2883
>>> gold_orders = final_data[final_data['membership'] == 'Gold']
>>> avg_gold_order_value = gold_orders['total_amount'].mean()
>>> round(avg_gold_order_value, 2)
np.float64(797.15)
>>> high_rating_orders = final_data[final_data['rating'] >= 4.5]
>>> high_rating_orders
      order_id  user_id  restaurant_id order_date  total_amount                restaurant_name_x  ...       city membership restaurant_name_y  cuisine rating  quarter
1            2     2693            309 2023-01-18        546.68   Ruchi Curry House Multicuisine  ...       Pune    Regular    Restaurant_309   Indian    4.5   2023Q1
3            4      319            224 2023-10-04       1155.97           Darbar Kitchen Non-Veg  ...  Bangalore       Gold    Restaurant_224  Chinese    4.8   2023Q4
5            6     2933            499 2023-07-12       1497.22   Annapurna Tiffins South Indian  ...    Chennai    Regular    Restaurant_499  Mexican    4.9   2023Q3
10          11      924            235 2023-12-10        523.82  Amma Delights Family Restaurant  ...    Chennai    Regular    Restaurant_235  Italian    4.5   2023Q4
17          18     1617            414 2023-04-23        736.89     Darbar Delights South Indian  ...       Pune       Gold    Restaurant_414  Chinese    4.7   2023Q2
...        ...      ...            ...        ...           ...                              ...  ...        ...        ...               ...      ...    ...      ...
9985      9986     1512            238 2023-08-21        239.32           New Foods South Indian  ...    Chennai       Gold    Restaurant_238  Chinese    4.7   2023Q3
9986      9987      923            285 2023-03-15        978.25        Ruchi Eatery North Indian  ...    Chennai       Gold    Restaurant_285  Mexican    4.8   2023Q1
9987      9988     2677            239 2023-04-05       1174.89     Sai Curry House North Indian  ...       Pune    Regular    Restaurant_239   Indian    4.9   2023Q2
9994      9995     1257            328 2023-11-12        137.96         Ruchi Curry House Andhra  ...  Bangalore       Gold    Restaurant_328  Mexican    4.6   2023Q4
9995      9996     2528            249 2023-05-21       1211.96       Royal Kitchen North Indian  ...  Hyderabad       Gold    Restaurant_249  Italian    4.7   2023Q2

[3374 rows x 13 columns]
>>> high_rating_orders.shape
(3374, 13)
>>> high_rating_orders.shape[0]
3374
>>> gold_chennai_orders = final_data[
...     (final_data['membership'] == 'Gold') &
...     (final_data['city'] == 'Chennai')
... ]
>>> gold_chennai_orders.shape[0]
1337
>>> gold_chennai_orders
      order_id  user_id  restaurant_id order_date  total_amount                    restaurant_name_x  ...     city membership restaurant_name_y  cuisine rating  quarter
2            3     2084            107 2023-07-15        163.93                Spice Kitchen Punjabi  ...  Chennai       Gold    Restaurant_107  Mexican    4.0   2023Q3
8            9      364              7 2023-12-05        953.30                Ruchi Biryani Punjabi  ...  Chennai       Gold      Restaurant_7  Italian    3.2   2023Q4
13          14      364            112 2023-09-24        898.24                   Grand Cafe Punjabi  ...  Chennai       Gold    Restaurant_112  Chinese    3.2   2023Q3
25          26     2915            129 2023-12-24        933.31                New Cafe North Indian  ...  Chennai       Gold    Restaurant_129   Indian    4.1   2023Q4
29          30     2009             18 2023-04-23        996.26  Annapurna Kitchen Family Restaurant  ...  Chennai       Gold     Restaurant_18  Italian    4.5   2023Q2
...        ...      ...            ...        ...           ...                                  ...  ...      ...        ...               ...      ...    ...      ...
9948      9949     1709            449 2023-07-02        967.36          Sai Restaurant South Indian  ...  Chennai       Gold    Restaurant_449   Indian    4.5   2023Q3
9959      9960      807             17 2023-02-15        516.37               Udupi Delights Non-Veg  ...  Chennai       Gold     Restaurant_17   Indian    4.6   2023Q1
9985      9986     1512            238 2023-08-21        239.32               New Foods South Indian  ...  Chennai       Gold    Restaurant_238  Chinese    4.7   2023Q3
9986      9987      923            285 2023-03-15        978.25            Ruchi Eatery North Indian  ...  Chennai       Gold    Restaurant_285  Mexican    4.8   2023Q1
9992      9993     2519             33 2023-02-23        692.26                   Amma Foods Non-Veg  ...  Chennai       Gold     Restaurant_33  Italian    4.2   2023Q1

[1337 rows x 13 columns]
>>> gold_chennai_orders.shape
(1337, 13)
>>>
KeyboardInterrupt
>>> final_data.shape[0]
10000
>>> final_data.head(20)
    order_id  user_id  restaurant_id order_date  total_amount                restaurant_name_x  ...       city membership restaurant_name_y  cuisine rating  quarter
0          1     2508            450 2023-02-18        842.97                New Foods Chinese  ...  Hyderabad    Regular    Restaurant_450  Mexican    3.2   2023Q1
1          2     2693            309 2023-01-18        546.68   Ruchi Curry House Multicuisine  ...       Pune    Regular    Restaurant_309   Indian    4.5   2023Q1
2          3     2084            107 2023-07-15        163.93            Spice Kitchen Punjabi  ...    Chennai       Gold    Restaurant_107  Mexican    4.0   2023Q3
3          4      319            224 2023-10-04       1155.97           Darbar Kitchen Non-Veg  ...  Bangalore       Gold    Restaurant_224  Chinese    4.8   2023Q4
4          5     1064            293 2023-12-25       1321.91        Royal Eatery South Indian  ...       Pune    Regular    Restaurant_293  Italian    3.0   2023Q4
5          6     2933            499 2023-07-12       1497.22   Annapurna Tiffins South Indian  ...    Chennai    Regular    Restaurant_499  Mexican    4.9   2023Q3
6          7      970             35 2023-05-30        129.21       Royal Biryani North Indian  ...  Bangalore    Regular     Restaurant_35  Chinese    3.9   2023Q2
7          8      891             57 2023-11-07        269.19               Spice Mess Punjabi  ...       Pune    Regular     Restaurant_57  Mexican    4.4   2023Q4
8          9      364              7 2023-12-05        953.30            Ruchi Biryani Punjabi  ...    Chennai       Gold      Restaurant_7  Italian    3.2   2023Q4
9         10     2972            183 2023-12-30        351.41         Taste of Biryani Non-Veg  ...  Bangalore    Regular    Restaurant_183  Chinese    3.7   2023Q4
10        11      924            235 2023-12-10        523.82  Amma Delights Family Restaurant  ...    Chennai    Regular    Restaurant_235  Italian    4.5   2023Q4
11        12      884            423 2023-10-27       1484.65       Royal Tiffins Multicuisine  ...       Pune       Gold    Restaurant_423   Indian    3.2   2023Q4
12        13     1958            244 2023-08-11        216.59        Amma Tiffins South Indian  ...    Chennai    Regular    Restaurant_244  Italian    4.3   2023Q3
13        14      364            112 2023-09-24        898.24               Grand Cafe Punjabi  ...    Chennai       Gold    Restaurant_112  Chinese    3.2   2023Q3
14        15     1733            383 2023-07-17       1098.41        Amma Biryani North Indian  ...       Pune    Regular    Restaurant_383   Indian    3.1   2023Q3
15        16     1321            149 2023-07-17        475.74     Amma Restaurant South Indian  ...       Pune       Gold    Restaurant_149  Mexican    3.6   2023Q3
16        17     1896            421 2023-04-09       1002.51              Ruchi Foods Chinese  ...       Pune    Regular    Restaurant_421   Indian    3.0   2023Q2
17        18     1617            414 2023-04-23        736.89     Darbar Delights South Indian  ...       Pune       Gold    Restaurant_414  Chinese    4.7   2023Q2
18        19      330             73 2023-12-27        392.59                Spice Mess Andhra  ...    Chennai    Regular     Restaurant_73  Mexican    3.1   2023Q4
19        20     2567             52 2023-02-03        362.01   Udupi Curry House South Indian  ...  Bangalore       Gold     Restaurant_52  Mexican    4.9   2023Q1

[20 rows x 13 columns]
>>>