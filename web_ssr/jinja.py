from fastapi.templating import Jinja2Templates
import jinja2

def human_datetime(datetime):
    months_uk = ["січ","лют","бер","кві","тра","чер","лип","сер","вер","жов","лис","гру"]
    return f"{datetime.day} {months_uk[datetime.month-1]} {datetime.year}, {datetime:%H:%M}"

def iso_datetime(datetime):
    return datetime.strftime("%Y-%m-%dT%H:%M")

jinja_env = jinja2.Environment(loader=jinja2.FileSystemLoader("web_ssr/templates"))
jinja_env.filters["human_datetime"] = human_datetime
jinja_env.filters["iso_datetime"] = iso_datetime

templates = Jinja2Templates(env=jinja_env)