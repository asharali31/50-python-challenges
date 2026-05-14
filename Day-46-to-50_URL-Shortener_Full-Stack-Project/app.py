from flask import Flask, request, redirect, render_template
import random
import string

from models import (
    init_db, 
    insert_url, 
    get_url, 
    increment_visit_count, 
    get_all_urls, 
    delete_url_by_code
)

app = Flask(__name__)

init_db()

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))

@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == "POST":
        original_url = request.form['url']
        short_code = generate_short_code()
        insert_url(original_url, short_code)
        return redirect("/")
    all_urls = get_all_urls()
    return render_template("index.html", all_urls=all_urls)

@app.route("/about")
def about():
    return "This is a simple Flask application." 

@app.route("/<short_code>")
def redirect_to_url(short_code):
    url_data = get_url(short_code)
    if url_data:
        increment_visit_count(short_code)
        return redirect(url_data[1])
    return render_template("404.html"), 404

@app.route("/delete/<short_code>", methods=['POST'])
def delete_url(short_code):
    delete_url_by_code(short_code)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True) 