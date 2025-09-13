# GovInfo API Client and Mock Server

This project contains a Python client and a mock server for the `govinfo` API. It was created to demonstrate how to interact with the API and to provide a local development environment that mimics the API's behavior.

## Features

- **API Client (`govinfo_client.py`):** A script to fetch and display collections from the `govinfo` API.
- **Mock Server (`mock_api.py`):** A Flask-based server that simulates the `/collections` endpoint of the `govinfo` API.

## Setup

1. **Install Dependencies:**
   You need Python 3 and `pip` installed. To install the required Python libraries, run:
   ```bash
   pip install requests Flask
   ```

## How to Run

You can run the client to connect to either the live `govinfo` API or the local mock server.

### 1. Running the Mock API Server

To start the mock server, run the following command in your terminal:

```bash
python mock_api.py
```

The server will start on `http://127.0.0.1:5000`. It provides a single endpoint, `/collections`, which returns a static list of `govinfo` collections.

### 2. Running the API Client

The client can be configured to point to any API base URL using the `API_BASE_URL` environment variable.

**To connect to the live `govinfo` API (default):**

Simply run the script:
```bash
python govinfo_client.py
```
This will connect to `https://api.govinfo.gov`.

**To connect to the local mock server:**

First, make sure the mock server is running in a separate terminal. Then, run the client with the `API_BASE_URL` environment variable set to the mock server's address:

```bash
API_BASE_URL="http://127.0.0.1:5000" python govinfo_client.py
```

This will connect to your local mock server, and you should see the same collection data as provided by the mock server.

You can also set a `GOVINFO_API_KEY` environment variable to use your own API key when connecting to the live `govinfo` API. If not set, it defaults to the `DEMO_KEY`.
