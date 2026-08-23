{% raw %}{{ config(alias='features', format='parquet', location='data/features/features.parquet') }}{% endraw %}

select *
from read_parquet('data/approved/creditcard.parquet')
