select *
from {% raw %}{{ ref('features') }}{% endraw %}
where Class is null
