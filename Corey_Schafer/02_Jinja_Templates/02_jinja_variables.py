# fastapi dev filename.py  ==> when using pip package for debugging and reload
# fastapi run filename.py ==> when using pip package for running the application which gives performance. Used in Production.
# uv run fastapi dev filename.py ==> when using uv as package for debugging and reload
# uv run fastapi run filename.py ==> when using uv as package for running the application which gives performance. Used in Production.

# To run directly
# python -m uvicorn 01_template_response:app

# http://127.0.0.1:8000/docs -> To open swagger ui
# http://127.0.0.1:8000/redoc -> Modern Docs

# (fastapi-yt-tutorial) PS D:\FastAPI_YT_Tutorial\Corey_Schafer>  & 'd:\FastAPI_YT_Tutorial\.venv\Scripts\python.exe' 'c:\Users\PSG\.vscode\extensions\ms-python.debugpy-2026.6.0-win32-x64\bundled\libs\debugpy\launcher' '53528' '--' '-m' 'uvicorn' 'hello_world:app' '--host' '127.0.0.1' '--port' '8000' 
# INFO:     Started server process [34904]
# INFO:     Waiting for application startup.
# INFO:     Application startup complete.
# ERROR:    [Errno 10048] error while attempting to bind on address ('127.0.0.1', 8000): [winerror 10048] only one usage of each socket address (protocol/network address/port) is normally permitted
# INFO:     Waiting for application shutdown.
# INFO:     Application shutdown complete.
# (fastapi-yt-tutorial) PS D:\FastAPI_YT_Tutorial\Corey_Schafer>

# Follow the below commands when you encounter the above commands.

# netstat -ano | findstr :8000 ==> Put this in Powershell
# taskkill /PID 44204 /F  ==> 44204 should match with the value of last column of above command


# What are Templates?
# A template is an HTML file with placeholders that FastAPI fills in before sending it to the browser.

# FastAPI can act as both:
# A web server that renders HTML pages using templates (such as Jinja2).
# An API server that returns JSON data for frontends, mobile apps, or other services.

# Jinja2 is the templating engine that FastAPI uses and it is the same one that Flask uses also.

# Now we need to create templates directory in our project. 
# This is the convention in FastAPI and in Flask Projects
from fastapi import FastAPI

from fastapi import Request
from fastapi.templating import Jinja2Templates 

app = FastAPI()

templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id" : 1,
        "author" : "Corey Schafer",
        "title" : "FastAPI is Awesome",
        "content" : "This framework is really easy to use and super fast",
        "date_posted" : "April 10, 2025",
    },
    {  
        "id" : 2,
        "author" : "Jane Doe",
        "title" : "FastAPI is great for Web Developement",
        "content" : "Python is a great language for web development and fastapi makes it even better",
        "date posted" : "April 21, 2025",
    },
]
print(f"{posts[0]['title']}")

# I want our root "/" and "/post" to show the same page (information)
# This False is included because it returns only template content, we dont want to display it in the docs
@app.get('/posts', include_in_schema=False)
# To display the template response in Home Endpoint
# This False is included because it returns only template content, we dont want to display it in the docs
@app.get('/',  include_in_schema=False)
def home(request:Request): # we have to pass request parameter as an argument because jinja2 requires it.
    c = 3 + 4 # Keep the Breakpoint here
    print(f"Value of c : {c}")
    print(f"Post index 0 : {posts[0]['title']}")
                                                                     # To dynamically render our data
    return templates.TemplateResponse(request, "home_variables.html", {"posts":posts})

@app.get("/api/posts")
def get_posts():
    return posts


# Keep the below json in the launch.json which is inside .vscode folder

# {
#     "version": "0.2.0",
#     "configurations": [
#         {
#             "name": "Debug FastAPI",
#             "type": "debugpy",
#             "request": "launch",
#             "module": "uvicorn",
#             "cwd": "${workspaceFolder}/Corey_Schafer/02_Jinja_Templates",
#             "args": [
#                 "01_template_response:app",
#                 "--host",
#                 "127.0.0.1",
#                 "--port",
#                 "8000"
#             ],
#             "justMyCode": true
#         }
#     ]
# }



