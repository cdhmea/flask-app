from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

items = [
    {
        "id": 1,
        "title": "Подтягивания",
        "category": "Спина",
        "notes": "Строгая техпника, полная амплитуда движения",
    },
    {
        "id": 2,
        "title": "Отжимания на брусьях",
        "category": "Грудь / Трицепс",
        "notes": "Небольшой наклон корпуса вперед",
    },
    {
        "id": 3,
        "title": "Подъем ног в висе",
        "category": "Пресс",
        "notes": "Контроль движения вниз",
    },
]
next_id = 4


def find_item(item_id: int):
    return next((item for item in items if item["id"] == item_id), None)


@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    if query:
        filtered = [item for item in items if query in item["title"].lower()]
    else:
        filtered = items
    return render_template("index.html", items=filtered, query=query)


@app.route("/add", methods=["GET", "POST"])
def add_item():
    global next_id
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        notes = request.form.get("notes", "").strip()

        if title:
            items.append(
                {
                    "id": next_id,
                    "title": title,
                    "category": category or "General",
                    "notes": notes,
                }
            )
            next_id += 1
        return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/edit/<int:item_id>", methods=["GET", "POST"])
def edit_item(item_id: int):
    item = find_item(item_id)
    if not item:
        return "Not found", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            item["title"] = title
        item["category"] = request.form.get("category", "").strip() or "General"
        item["notes"] = request.form.get("notes", "").strip()
        return redirect(url_for("index"))

    return render_template("edit.html", item=item)


@app.route("/delete/<int:item_id>", methods=["POST"])
def delete_item(item_id: int):
    global items
    items = [item for item in items if item["id"] != item_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)