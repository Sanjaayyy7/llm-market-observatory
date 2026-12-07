select * from {{ ref('source_freshness') }} where is_stale and blocks_refresh
