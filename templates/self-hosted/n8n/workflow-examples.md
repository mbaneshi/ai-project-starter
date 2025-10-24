# n8n Workflow Automation Examples
# Common automation patterns for modern applications

## 1. User Registration Workflow

```json
{
  "name": "User Registration Workflow",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "user-registration",
        "responseMode": "responseNode",
        "options": {}
      },
      "id": "webhook-trigger",
      "name": "Webhook Trigger",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "operation": "create",
        "table": "users",
        "columns": "id,email,name,created_at",
        "values": "={{$json.id}},={{$json.email}},={{$json.name}},={{$now}}"
      },
      "id": "create-user",
      "name": "Create User in Database",
      "type": "n8n-nodes-base.postgres",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "fromEmail": "noreply@yourdomain.com",
        "toEmail": "={{$json.email}}",
        "subject": "Welcome to Our Platform",
        "message": "Hi {{$json.name}}, welcome to our platform!",
        "options": {}
      },
      "id": "send-welcome-email",
      "name": "Send Welcome Email",
      "type": "n8n-nodes-base.emailSend",
      "typeVersion": 1,
      "position": [680, 300]
    },
    {
      "parameters": {
        "respondWith": "json",
        "responseBody": "={{{\"success\": true, \"message\": \"User created successfully\", \"userId\": $json.id}}}"
      },
      "id": "response",
      "name": "Success Response",
      "type": "n8n-nodes-base.respondToWebhook",
      "typeVersion": 1,
      "position": [900, 300]
    }
  ],
  "connections": {
    "Webhook Trigger": {
      "main": [
        [
          {
            "node": "Create User in Database",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Create User in Database": {
      "main": [
        [
          {
            "node": "Send Welcome Email",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Send Welcome Email": {
      "main": [
        [
          {
            "node": "Success Response",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  }
}
```

## 2. File Processing Workflow

```json
{
  "name": "File Processing Workflow",
  "nodes": [
    {
      "parameters": {
        "bucketName": "app-uploads",
        "operation": "list",
        "prefix": "pending/"
      },
      "id": "check-files",
      "name": "Check for New Files",
      "type": "n8n-nodes-base.awsS3",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict"
          },
          "conditions": [
            {
              "id": "condition1",
              "leftValue": "={{$json.Key}}",
              "rightValue": "pending/",
              "operator": {
                "type": "string",
                "operation": "startsWith"
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "id": "filter-files",
      "name": "Filter Pending Files",
      "type": "n8n-nodes-base.if",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "bucketName": "app-uploads",
        "operation": "download",
        "key": "={{$json.Key}}"
      },
      "id": "download-file",
      "name": "Download File",
      "type": "n8n-nodes-base.awsS3",
      "typeVersion": 1,
      "position": [680, 200]
    },
    {
      "parameters": {
        "operation": "move",
        "sourceKey": "={{$json.Key}}",
        "destinationKey": "={{$json.Key.replace('pending/', 'processed/')}}"
      },
      "id": "move-file",
      "name": "Move to Processed",
      "type": "n8n-nodes-base.awsS3",
      "typeVersion": 1,
      "position": [900, 200]
    },
    {
      "parameters": {
        "operation": "create",
        "table": "file_processing_log",
        "columns": "filename,status,processed_at",
        "values": "={{$json.Key}},processed,={{$now}}"
      },
      "id": "log-processing",
      "name": "Log Processing",
      "type": "n8n-nodes-base.postgres",
      "typeVersion": 1,
      "position": [1120, 200]
    }
  ]
}
```

## 3. API Integration Workflow

```json
{
  "name": "External API Integration",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "cronExpression",
              "expression": "0 */5 * * * *"
            }
          ]
        }
      },
      "id": "schedule-trigger",
      "name": "Every 5 Minutes",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "url": "https://api.external-service.com/data",
        "authentication": "predefinedCredentialType",
        "nodeCredentialType": "httpHeaderAuth",
        "options": {}
      },
      "id": "fetch-data",
      "name": "Fetch External Data",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "operation": "upsert",
        "table": "external_data",
        "columns": "id,data,updated_at",
        "values": "={{$json.id}},={{JSON.stringify($json)}},={{$now}}"
      },
      "id": "store-data",
      "name": "Store Data",
      "type": "n8n-nodes-base.postgres",
      "typeVersion": 1,
      "position": [680, 300]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict"
          },
          "conditions": [
            {
              "id": "condition1",
              "leftValue": "={{$json.priority}}",
              "rightValue": "high",
              "operator": {
                "type": "string",
                "operation": "equals"
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "id": "check-priority",
      "name": "Check Priority",
      "type": "n8n-nodes-base.if",
      "typeVersion": 1,
      "position": [900, 300]
    },
    {
      "parameters": {
        "fromEmail": "alerts@yourdomain.com",
        "toEmail": "admin@yourdomain.com",
        "subject": "High Priority Data Alert",
        "message": "High priority data received: {{$json.id}}",
        "options": {}
      },
      "id": "send-alert",
      "name": "Send Alert",
      "type": "n8n-nodes-base.emailSend",
      "typeVersion": 1,
      "position": [1120, 200]
    }
  ]
}
```

## 4. Error Handling Workflow

```json
{
  "name": "Error Handling Workflow",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "error-handler",
        "responseMode": "responseNode",
        "options": {}
      },
      "id": "error-webhook",
      "name": "Error Webhook",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "operation": "create",
        "table": "error_logs",
        "columns": "error_type,message,stack_trace,timestamp",
        "values": "={{$json.error_type}},={{$json.message}},={{$json.stack_trace}},={{$now}}"
      },
      "id": "log-error",
      "name": "Log Error",
      "type": "n8n-nodes-base.postgres",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict"
          },
          "conditions": [
            {
              "id": "condition1",
              "leftValue": "={{$json.severity}}",
              "rightValue": "critical",
              "operator": {
                "type": "string",
                "operation": "equals"
              }
            }
          ],
          "combinator": "and"
        },
        "options": {}
      },
      "id": "check-severity",
      "name": "Check Severity",
      "type": "n8n-nodes-base.if",
      "typeVersion": 1,
      "position": [680, 300]
    },
    {
      "parameters": {
        "url": "https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK",
        "sendBody": true,
        "bodyParameters": {
          "parameters": [
            {
              "name": "text",
              "value": "Critical Error Alert: {{$json.message}}"
            },
            {
              "name": "channel",
              "value": "#alerts"
            }
          ]
        },
        "options": {}
      },
      "id": "slack-alert",
      "name": "Slack Alert",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 1,
      "position": [900, 200]
    },
    {
      "parameters": {
        "respondWith": "json",
        "responseBody": "={{{\"success\": true, \"message\": \"Error logged successfully\"}}}"
      },
      "id": "response",
      "name": "Response",
      "type": "n8n-nodes-base.respondToWebhook",
      "typeVersion": 1,
      "position": [1120, 300]
    }
  ]
}
```

## 5. Data Synchronization Workflow

```json
{
  "name": "Data Sync Workflow",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "cronExpression",
              "expression": "0 0 */6 * * *"
            }
          ]
        }
      },
      "id": "schedule-trigger",
      "name": "Every 6 Hours",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "operation": "select",
        "table": "users",
        "where": "updated_at > NOW() - INTERVAL '6 hours'"
      },
      "id": "get-updated-users",
      "name": "Get Updated Users",
      "type": "n8n-nodes-base.postgres",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "url": "https://api.crm-system.com/users",
        "sendBody": true,
        "bodyParameters": {
          "parameters": [
            {
              "name": "users",
              "value": "={{$json}}"
            }
          ]
        },
        "options": {}
      },
      "id": "sync-to-crm",
      "name": "Sync to CRM",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 1,
      "position": [680, 300]
    },
    {
      "parameters": {
        "operation": "update",
        "table": "sync_log",
        "updateKey": "last_sync",
        "columns": "last_sync,status",
        "values": "={{$now}},success"
      },
      "id": "update-sync-log",
      "name": "Update Sync Log",
      "type": "n8n-nodes-base.postgres",
      "typeVersion": 1,
      "position": [900, 300]
    }
  ]
}
```

## Integration with FastAPI

```python
# FastAPI webhook endpoint for n8n
from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()

@app.post("/webhook/n8n/user-registration")
async def n8n_user_registration(data: dict):
    """Webhook endpoint for n8n user registration workflow"""
    try:
        # Process the data from n8n
        user_id = data.get("id")
        email = data.get("email")
        name = data.get("name")
        
        # Additional processing if needed
        # ...
        
        return {"success": True, "message": "User registration processed"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/webhook/n8n/error-handler")
async def n8n_error_handler(data: dict):
    """Webhook endpoint for n8n error handling workflow"""
    try:
        error_type = data.get("error_type")
        message = data.get("message")
        stack_trace = data.get("stack_trace")
        
        # Process error data
        # ...
        
        return {"success": True, "message": "Error logged"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

## Environment Variables

```bash
# .env for n8n
N8N_HOST=automation.yourdomain.com
N8N_PROTOCOL=https
WEBHOOK_URL=https://automation.yourdomain.com
DB_TYPE=postgresdb
DB_POSTGRESDB_HOST=postgres
DB_POSTGRESDB_DATABASE=n8n
DB_POSTGRESDB_USER=n8n
DB_POSTGRESDB_PASSWORD=n8n_password
EXECUTIONS_MODE=queue
QUEUE_BULL_REDIS_HOST=redis
QUEUE_BULL_REDIS_PORT=6379
N8N_ENCRYPTION_KEY=your_encryption_key_here
N8N_BASIC_AUTH_USER=admin
N8N_BASIC_AUTH_PASSWORD=admin_password
```

## Setup Instructions

1. **Deploy n8n**: Use the docker-compose.yml configuration
2. **Access Console**: Navigate to https://automation.yourdomain.com
3. **Create Workflows**: Import the example workflows above
4. **Configure Credentials**: Set up database, email, and API credentials
5. **Test Workflows**: Verify all workflows execute correctly
6. **Monitor**: Set up monitoring and alerting for workflow failures
