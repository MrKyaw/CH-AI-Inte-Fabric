# `infra/database.xml`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `d6324c71da2483ac17a48a91a78d22e967371911c0d8fd0fd28dbf4de1a75e9a` · 24 source lines.

[Source](../../../infra/database.xml) · [Walkthrough index](../index.md)

### Line 1

```text
<clickhouse>
```

Define XML configuration structure `<clickhouse>` for this service.

### Line 2

```text
  <max_thread_pool_size>512</max_thread_pool_size>
```

Set XML option `max_thread_pool_size` to `512`.

### Line 3

```text
  <max_thread_pool_free_size>64</max_thread_pool_free_size>
```

Set XML option `max_thread_pool_free_size` to `64`.

### Line 4

```text
  <max_io_thread_pool_size>32</max_io_thread_pool_size>
```

Set XML option `max_io_thread_pool_size` to `32`.

### Line 5

```text
  <max_concurrent_queries>16</max_concurrent_queries>
```

Set XML option `max_concurrent_queries` to `16`.

### Line 6

```text
  <logger><level>warning</level></logger>
```

Set XML option `logger` to `<level>warning</level>`.

### Line 7

```text
  <trace_log remove="1"/>
```

Define XML configuration structure `<trace_log remove="1"/>` for this service.

### Line 8

```text
  <text_log remove="1"/>
```

Define XML configuration structure `<text_log remove="1"/>` for this service.

### Line 9

```text
  <metric_log remove="1"/>
```

Define XML configuration structure `<metric_log remove="1"/>` for this service.

### Line 10

```text
  <asynchronous_metric_log remove="1"/>
```

Define XML configuration structure `<asynchronous_metric_log remove="1"/>` for this service.

### Line 11

```text
  <processors_profile_log remove="1"/>
```

Define XML configuration structure `<processors_profile_log remove="1"/>` for this service.

### Line 12

```text
  <background_pool_size>4</background_pool_size>
```

Set XML option `background_pool_size` to `4`.

### Line 13

```text
  <background_schedule_pool_size>8</background_schedule_pool_size>
```

Set XML option `background_schedule_pool_size` to `8`.

### Line 14

```text
  <background_message_broker_schedule_pool_size>4</background_message_broker_schedule_pool_size>
```

Set XML option `background_message_broker_schedule_pool_size` to `4`.

### Line 15

```text
  <background_distributed_schedule_pool_size>4</background_distributed_schedule_pool_size>
```

Set XML option `background_distributed_schedule_pool_size` to `4`.

### Line 16

```text
  <background_fetches_pool_size>4</background_fetches_pool_size>
```

Set XML option `background_fetches_pool_size` to `4`.

### Line 17

```text
  <mark_cache_size>134217728</mark_cache_size>
```

Set XML option `mark_cache_size` to `134217728`.

### Line 18

```text
  <uncompressed_cache_size>33554432</uncompressed_cache_size>
```

Set XML option `uncompressed_cache_size` to `33554432`.

### Line 19

```text
  <merge_tree>
```

Define XML configuration structure `<merge_tree>` for this service.

### Line 20

```text
    <number_of_free_entries_in_pool_to_execute_mutation>2</number_of_free_entries_in_pool_to_execute_mutation>
```

Set XML option `number_of_free_entries_in_pool_to_execute_mutation` to `2`.

### Line 21

```text
    <number_of_free_entries_in_pool_to_lower_max_size_of_merge>2</number_of_free_entries_in_pool_to_lower_max_size_of_merge>
```

Set XML option `number_of_free_entries_in_pool_to_lower_max_size_of_merge` to `2`.

### Line 22

```text
    <number_of_free_entries_in_pool_to_execute_optimize_entire_partition>2</number_of_free_entries_in_pool_to_execute_optimize_entire_partition>
```

Set XML option `number_of_free_entries_in_pool_to_execute_optimize_entire_partition` to `2`.

### Line 23

```text
  </merge_tree>
```

Define XML configuration structure `</merge_tree>` for this service.

### Line 24

```text
</clickhouse>
```

Define XML configuration structure `</clickhouse>` for this service.
