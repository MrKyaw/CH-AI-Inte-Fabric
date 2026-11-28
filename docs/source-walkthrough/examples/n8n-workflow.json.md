# `examples/n8n-workflow.json`

Generated; edit the source or generator, then regenerate.

Purpose: the behavior defined by this source file.

SHA-256: `b2c78c3677db821f7b93cd8c47b9c25551cadac9662f954f9dc2e7b6e3029476` · 72 source lines.

[Source](../../../examples/n8n-workflow.json) · [Walkthrough index](../index.md)

### Line 1

```text
{
```

Complete the JSON array/object structure consumed by the integration.

### Line 2

```text
  "id": "fabric-demo",
```

Encode field `id` as `"fabric-demo"` in the integration payload.

### Line 3

```text
  "name": "AI Integration Fabric - verified HTTP journey",
```

Encode field `name` as `"AI Integration Fabric - verified HTTP journey"` in the integration payload.

### Line 4

```text
  "active": false,
```

Encode field `active` as `false` in the integration payload.

### Line 5

```text
  "nodes": [
```

Encode field `nodes` as `&#91;` in the integration payload.

### Line 6

```text
    {
```

Complete the JSON array/object structure consumed by the integration.

### Line 7

```text
      "id": "start",
```

Encode field `id` as `"start"` in the integration payload.

### Line 8

```text
      "name": "Run demo",
```

Encode field `name` as `"Run demo"` in the integration payload.

### Line 9

```text
      "type": "n8n-nodes-base.manualTrigger",
```

Encode field `type` as `"n8n-nodes-base.manualTrigger"` in the integration payload.

### Line 10

```text
      "typeVersion": 1,
```

Encode field `typeVersion` as `1` in the integration payload.

### Line 11

```text
      "position": [0, 0],
```

Encode field `position` as `&#91;0, 0&#93;` in the integration payload.

### Line 12

```text
      "parameters": {}
```

Encode field `parameters` as `{}` in the integration payload.

### Line 13

```text
    },
```

Complete the JSON array/object structure consumed by the integration.

### Line 14

```text
    {
```

Complete the JSON array/object structure consumed by the integration.

### Line 15

```text
      "id": "insert",
```

Encode field `id` as `"insert"` in the integration payload.

### Line 16

```text
      "name": "Ingest document",
```

Encode field `name` as `"Ingest document"` in the integration payload.

### Line 17

```text
      "type": "n8n-nodes-base.httpRequest",
```

Encode field `type` as `"n8n-nodes-base.httpRequest"` in the integration payload.

### Line 18

```text
      "typeVersion": 4.2,
```

Encode field `typeVersion` as `4.2` in the integration payload.

### Line 19

```text
      "position": [240, 0],
```

Encode field `position` as `&#91;240, 0&#93;` in the integration payload.

### Line 20

```text
      "parameters": {
```

Encode field `parameters` as `{` in the integration payload.

### Line 21

```text
        "method": "POST",
```

Encode field `method` as `"POST"` in the integration payload.

### Line 22

```text
        "url": "http://api:18080/documents",
```

Encode field `url` as `"http://api:18080/documents"` in the integration payload.

### Line 23

```text
        "sendHeaders": true,
```

Encode field `sendHeaders` as `true` in the integration payload.

### Line 24

```text
        "headerParameters": {"parameters": [{"name": "Authorization", "value": "={{ 'Bearer ' + $env.FABRIC_DEMO_TOKEN }}"}]},
```

Encode field `headerParameters` as `{"parameters": &#91;{"name": "Authorization", "value": "={{ 'Bearer ' + $env.FABRIC_DEMO_TOKEN }}"}&#93;}` in the integration payload.

### Line 25

```text
        "sendBody": true,
```

Encode field `sendBody` as `true` in the integration payload.

### Line 26

```text
        "specifyBody": "json",
```

Encode field `specifyBody` as `"json"` in the integration payload.

### Line 27

```text
        "jsonBody": "={\"documents\":[{\"tenant_id\":\"demo\",\"document_id\":\"n8n-example\",\"text\":\"Workflows call bounded, tenant-scoped domain endpoints.\",\"embedding\":[1,0,0],\"model_version\":\"test\",\"metadata\":{\"source\":\"n8n\"}}]}",
```

Encode field `jsonBody` as `"={\"documents\":&#91;{\"tenant_id\":\"demo\",\"document_id\":\"n8n-example\",\"text\":\"Workflows call bounded, tenant-scoped domain endpoints.\",\"embedding\":&#91;1,0,0&#93;,\"model_version\":\"test\",\"metadata\":{\"source\":\"n8n\"}}&#93;}"` in the integration payload.

### Line 28

```text
        "options": {"timeout": 15000}
```

Encode field `options` as `{"timeout": 15000}` in the integration payload.

### Line 29

```text
      }
```

Complete the JSON array/object structure consumed by the integration.

### Line 30

```text
    },
```

Complete the JSON array/object structure consumed by the integration.

### Line 31

```text
    {
```

Complete the JSON array/object structure consumed by the integration.

### Line 32

```text
      "id": "search",
```

Encode field `id` as `"search"` in the integration payload.

### Line 33

```text
      "name": "Retrieve sources",
```

Encode field `name` as `"Retrieve sources"` in the integration payload.

### Line 34

```text
      "type": "n8n-nodes-base.httpRequest",
```

Encode field `type` as `"n8n-nodes-base.httpRequest"` in the integration payload.

### Line 35

```text
      "typeVersion": 4.2,
```

Encode field `typeVersion` as `4.2` in the integration payload.

### Line 36

```text
      "position": [480, 0],
```

Encode field `position` as `&#91;480, 0&#93;` in the integration payload.

### Line 37

```text
      "parameters": {
```

Encode field `parameters` as `{` in the integration payload.

### Line 38

```text
        "method": "POST",
```

Encode field `method` as `"POST"` in the integration payload.

### Line 39

```text
        "url": "http://api:18080/search",
```

Encode field `url` as `"http://api:18080/search"` in the integration payload.

### Line 40

```text
        "sendHeaders": true,
```

Encode field `sendHeaders` as `true` in the integration payload.

### Line 41

```text
        "headerParameters": {"parameters": [{"name": "Authorization", "value": "={{ 'Bearer ' + $env.FABRIC_DEMO_TOKEN }}"}]},
```

Encode field `headerParameters` as `{"parameters": &#91;{"name": "Authorization", "value": "={{ 'Bearer ' + $env.FABRIC_DEMO_TOKEN }}"}&#93;}` in the integration payload.

### Line 42

```text
        "sendBody": true,
```

Encode field `sendBody` as `true` in the integration payload.

### Line 43

```text
        "specifyBody": "json",
```

Encode field `specifyBody` as `"json"` in the integration payload.

### Line 44

```text
        "jsonBody": "={\"embedding\":[1,0,0],\"k\":1,\"metadata\":{\"source\":\"n8n\"}}",
```

Encode field `jsonBody` as `"={\"embedding\":&#91;1,0,0&#93;,\"k\":1,\"metadata\":{\"source\":\"n8n\"}}"` in the integration payload.

### Line 45

```text
        "options": {"timeout": 15000}
```

Encode field `options` as `{"timeout": 15000}` in the integration payload.

### Line 46

```text
      }
```

Complete the JSON array/object structure consumed by the integration.

### Line 47

```text
    },
```

Complete the JSON array/object structure consumed by the integration.

### Line 48

```text
    {
```

Complete the JSON array/object structure consumed by the integration.

### Line 49

```text
      "id": "rag",
```

Encode field `id` as `"rag"` in the integration payload.

### Line 50

```text
      "name": "Get cited extracts",
```

Encode field `name` as `"Get cited extracts"` in the integration payload.

### Line 51

```text
      "type": "n8n-nodes-base.httpRequest",
```

Encode field `type` as `"n8n-nodes-base.httpRequest"` in the integration payload.

### Line 52

```text
      "typeVersion": 4.2,
```

Encode field `typeVersion` as `4.2` in the integration payload.

### Line 53

```text
      "position": [720, 0],
```

Encode field `position` as `&#91;720, 0&#93;` in the integration payload.

### Line 54

```text
      "parameters": {
```

Encode field `parameters` as `{` in the integration payload.

### Line 55

```text
        "method": "POST",
```

Encode field `method` as `"POST"` in the integration payload.

### Line 56

```text
        "url": "http://api:18080/rag",
```

Encode field `url` as `"http://api:18080/rag"` in the integration payload.

### Line 57

```text
        "sendHeaders": true,
```

Encode field `sendHeaders` as `true` in the integration payload.

### Line 58

```text
        "headerParameters": {"parameters": [{"name": "Authorization", "value": "={{ 'Bearer ' + $env.FABRIC_DEMO_TOKEN }}"}]},
```

Encode field `headerParameters` as `{"parameters": &#91;{"name": "Authorization", "value": "={{ 'Bearer ' + $env.FABRIC_DEMO_TOKEN }}"}&#93;}` in the integration payload.

### Line 59

```text
        "sendBody": true,
```

Encode field `sendBody` as `true` in the integration payload.

### Line 60

```text
        "specifyBody": "json",
```

Encode field `specifyBody` as `"json"` in the integration payload.

### Line 61

```text
        "jsonBody": "={\"embedding\":[1,0,0],\"k\":1,\"metadata\":{\"source\":\"n8n\"}}",
```

Encode field `jsonBody` as `"={\"embedding\":&#91;1,0,0&#93;,\"k\":1,\"metadata\":{\"source\":\"n8n\"}}"` in the integration payload.

### Line 62

```text
        "options": {"timeout": 15000}
```

Encode field `options` as `{"timeout": 15000}` in the integration payload.

### Line 63

```text
      }
```

Complete the JSON array/object structure consumed by the integration.

### Line 64

```text
    }
```

Complete the JSON array/object structure consumed by the integration.

### Line 65

```text
  ],
```

Complete the JSON array/object structure consumed by the integration.

### Line 66

```text
  "connections": {
```

Encode field `connections` as `{` in the integration payload.

### Line 67

```text
    "Run demo": {"main": [[{"node": "Ingest document", "type": "main", "index": 0}]]},
```

Encode field `Run demo` as `{"main": &#91;&#91;{"node": "Ingest document", "type": "main", "index": 0}&#93;&#93;}` in the integration payload.

### Line 68

```text
    "Ingest document": {"main": [[{"node": "Retrieve sources", "type": "main", "index": 0}]]},
```

Encode field `Ingest document` as `{"main": &#91;&#91;{"node": "Retrieve sources", "type": "main", "index": 0}&#93;&#93;}` in the integration payload.

### Line 69

```text
    "Retrieve sources": {"main": [[{"node": "Get cited extracts", "type": "main", "index": 0}]]}
```

Encode field `Retrieve sources` as `{"main": &#91;&#91;{"node": "Get cited extracts", "type": "main", "index": 0}&#93;&#93;}` in the integration payload.

### Line 70

```text
  },
```

Complete the JSON array/object structure consumed by the integration.

### Line 71

```text
  "settings": {"executionOrder": "v1"}
```

Encode field `settings` as `{"executionOrder": "v1"}` in the integration payload.

### Line 72

```text
}
```

Complete the JSON array/object structure consumed by the integration.
