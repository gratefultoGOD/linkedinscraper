# LinkedIn Lead Extractor API

This API server uses the Groq API to generate Google dorks for finding leads on LinkedIn based on a user's prompt.

## Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your environment variables:**

   Create a `.env` file in the root of the project and add your Groq API key:
   ```
   GROQ_API_KEY="your-groq-api-key"
   ```

## Running the Server

To run the server, use the following command:
```bash
uvicorn main:app --reload
```

The server will be running at `http://127.0.0.1:8000`.

## API Usage

You can use `curl` to send a POST request to the `/generate-dork` endpoint.

**Example:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/generate-dork' \
  -H 'Content-Type: application/json' \
  -d '{
    "prompt": "I'\''m working on web development and I'\''m looking for lead who wants to create their own websites"
}'
```

**Example Response:**
```json
{
  "dork": "site:linkedin.com/in \"Web Development\" \"Website\" \"Founder\""
}
```
