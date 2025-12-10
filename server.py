from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import datetime

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def tracking(request: Request):
    # Ambil info dari request
    client_host = request.client.host
    user_agent = request.headers.get("user-agent", "unknown")
    
    # Dapatkan waktu akses
    access_time = datetime.datetime.utcnow().isoformat()
    
    # Ambil query param target_url
    target_url = request.query_params.get("target_url", None)
    
    # Simpan atau log data tracking (sederhana print di console)
    print(f"[{access_time}] IP: {client_host} - UserAgent: {user_agent}")
    
    # Buat halaman redirect ke target_url setelah 2 detik
    if target_url:
        html_content = f"""
        <html>
            <head>
                <meta http-equiv="refresh" content="2;url={target_url}" />
                <title>Redirecting...</title>
            </head>
            <body>
                <h3>Tracking info captured. Redirecting you now...</h3>
                <p>IP: {client_host}</p>
                <p>User Agent: {user_agent}</p>
                <p>If not redirected, <a href="{target_url}">click here</a>.</p>
            </body>
        </html>
        """
    else:
        html_content = "<html><body><h3>No target_url provided.</h3></body></html>"
    
    return HTMLResponse(content=html_content)

