# Strix LLM Configuration Guide

This guide covers all LLM provider configuration options for Strix.

## Required Environment Variables

```bash
export STRIX_LLM="<provider>/<model>"   # Required
export LLM_API_KEY="your-api-key"        # Required for most providers
```

---

## Provider Examples

### OpenAI

```bash
export STRIX_LLM="openai/gpt-5.4"
export LLM_API_KEY="sk-..."
```

**Recommended models:**
- `openai/gpt-5.4` - Best overall performance
- `openai/gpt-5.4-mini` - Good balance of cost and performance
- `openai/o3` - Advanced reasoning

---

### Anthropic (Claude)

```bash
export STRIX_LLM="anthropic/claude-sonnet-4-6"
export LLM_API_KEY="sk-ant-..."
```

**Recommended models:**
- `anthropic/claude-sonnet-4-6` - Best performance
- `anthropic/claude-haiku-4-5` - Fast and affordable

---

### Google (Gemini / Vertex AI)

```bash
# Via Gemini API
export STRIX_LLM="gemini/gemini-2.5-pro"
export LLM_API_KEY="AIza..."

# Via Vertex AI (requires Google Cloud auth)
export STRIX_LLM="vertex_ai/gemini-3-pro-preview"
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account.json"
export GOOGLE_CLOUD_PROJECT="your-project-id"
```

**Recommended models:**
- `vertex_ai/gemini-3-pro-preview` - Best performance
- `gemini/gemini-2.5-pro` - Great alternative

---

### Azure OpenAI

```bash
export STRIX_LLM="azure/gpt-5.4"
export LLM_API_KEY="your-azure-key"
export LLM_API_BASE="https://your-instance.openai.azure.com"
```

---

### Amazon Bedrock

```bash
export STRIX_LLM="bedrock/anthropic.claude-sonnet-4-6-20250514-v1:0"
export AWS_ACCESS_KEY_ID="your-key"
export AWS_SECRET_ACCESS_KEY="your-secret"
export AWS_REGION_NAME="us-east-1"
```

---

### Groq

```bash
export STRIX_LLM="groq/llama-3.3-70b-versatile"
export LLM_API_KEY="gsk_..."
```

---

### Together AI

```bash
export STRIX_LLM="together_ai/meta-llama/Llama-3-70b-chat-hf"
export LLM_API_KEY="..."
```

---

### OpenRouter

```bash
export STRIX_LLM="openrouter/anthropic/claude-sonnet-4-6"
export LLM_API_KEY="sk-or-..."
```

---

### Ollama (Local)

```bash
# Make sure Ollama is running: ollama serve
export STRIX_LLM="ollama/llama3.1"
# No API key needed for local models

# If using a custom Ollama endpoint:
export OLLAMA_API_BASE="http://localhost:11434"
```

---

### LM Studio (Local)

```bash
export STRIX_LLM="openai/your-model-name"
export LLM_API_KEY="lm-studio"
export LLM_API_BASE="http://localhost:1234/v1"
```

---

## Optional Environment Variables

```bash
# LLM timeout (seconds, default: 300)
export LLM_TIMEOUT="600"

# Maximum LLM retries (default: 5)
export STRIX_LLM_MAX_RETRIES="3"

# Reasoning effort (none, minimal, low, medium, high, xhigh)
export STRIX_REASONING_EFFORT="high"

# Force tool choice for the LLM
export STRIX_FORCE_REQUIRED_TOOL_CHOICE="false"
```

---

## Runtime Settings

```bash
# Custom sandbox image
export STRIX_IMAGE="ghcr.io/usestrix/strix-sandbox:1.1.0"

# Runtime backend (docker, podman)
export STRIX_RUNTIME_BACKEND="docker"

# Max local target size before refusing copy (MB)
export STRIX_MAX_LOCAL_COPY_MB="1024"

# Sandbox execution timeout (seconds)
export STRIX_SANDBOX_EXECUTION_TIMEOUT="120"

# Sandbox connect timeout (seconds)
export STRIX_SANDBOX_CONNECT_TIMEOUT="10"
```

---

## Reporting Settings

```bash
# Include proof-of-concept in reports (default: true)
export STRIX_INCLUDE_POC_IN_REPORT="true"
```

---

## Telemetry Settings

```bash
# Disable telemetry
export STRIX_TELEMETRY="false"
```

---

## Integration Settings

```bash
# Perplexity API for web search capabilities
export PERPLEXITY_API_KEY="pplx-..."
```

---

## Configuration File

Strix saves your configuration to `~/.strix/cli-config.json` so you don't have to re-enter it on every run.

---

## Recommended Models by Use Case

| Use Case | Provider | Model | Notes |
|----------|----------|-------|-------|
| Best overall | OpenAI | `openai/gpt-5.4` | Top performance, higher cost |
| Best value | Anthropic | `anthropic/claude-sonnet-4-6` | Excellent performance/cost |
| Fast scans | Groq | `groq/llama-3.3-70b-versatile` | Very fast inference |
| Local/offline | Ollama | `ollama/llama3.1` | No API key needed |
| Enterprise | Azure | `azure/gpt-5.4` | Compliance, private deployment |
| Budget | OpenRouter | `openrouter/meta-llama/llama-3.1-70b-instruct` | Free/cheap options |

---

## Troubleshooting

### "No LLM model configured"

Ensure `STRIX_LLM` is set:
```bash
export STRIX_LLM="openai/gpt-5.4"
```

### "API key not found"

Ensure `LLM_API_KEY` is set:
```bash
export LLM_API_KEY="your-api-key"
```

### Connection errors for local models

Make sure the local LLM server is running:
```bash
# For Ollama
ollama serve

# For LM Studio
# Start LM Studio and load a model
```

### Rate limiting

Strix automatically handles rate limits with exponential backoff. If you're hitting limits frequently:
1. Use a different provider/model
2. Reduce `STRIX_LLM_MAX_RETRIES`
3. Use a paid tier if on a free plan

---

## Free Models

Some providers offer free tiers or free models:

- **Google Gemini** - Free tier available with `gemini/gemini-2.5-flash`
- **Groq** - Free tier with rate limits
- **Ollama** - Always free, runs locally
- **LM Studio** - Always free, runs locally
- **OpenRouter** - Various free models available

For the best experience with Strix, we recommend using a paid model like `openai/gpt-5.4` or `anthropic/claude-sonnet-4-6`.
