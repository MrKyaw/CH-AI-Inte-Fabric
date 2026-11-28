# `infra/users.xml`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `bfe2dbe69b5265e2b469f38bda36126410cd744404dc4de6267b69d680f53d5e` · 12 source lines.

[Source](../../../infra/users.xml) · [Walkthrough index](../index.md)

### Line 1

```text
<clickhouse>
```

Define XML configuration structure `<clickhouse>` for this service.

### Line 2

```text
  <profiles>
```

Define XML configuration structure `<profiles>` for this service.

### Line 3

```text
    <default>
```

Define XML configuration structure `<default>` for this service.

### Line 4

```text
      <max_threads>2</max_threads>
```

Set XML option `max_threads` to `2`.

### Line 5

```text
      <max_insert_threads>1</max_insert_threads>
```

Set XML option `max_insert_threads` to `1`.

### Line 6

```text
      <max_memory_usage>536870912</max_memory_usage>
```

Set XML option `max_memory_usage` to `536870912`.

### Line 7

```text
      <log_queries>0</log_queries>
```

Set XML option `log_queries` to `0`.

### Line 8

```text
      <log_query_threads>0</log_query_threads>
```

Set XML option `log_query_threads` to `0`.

### Line 9

```text
      <log_processors_profiles>0</log_processors_profiles>
```

Set XML option `log_processors_profiles` to `0`.

### Line 10

```text
    </default>
```

Define XML configuration structure `</default>` for this service.

### Line 11

```text
  </profiles>
```

Define XML configuration structure `</profiles>` for this service.

### Line 12

```text
</clickhouse>
```

Define XML configuration structure `</clickhouse>` for this service.
