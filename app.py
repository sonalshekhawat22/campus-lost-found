import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

posts = []

@app.route('/')
def welcome():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        item_type = request.form.get('type')
        title = request.form.get('title')
        location = request.form.get('location')
        description = request.form.get('description')
        
        file = request.files.get('photo')
        filename = ""
        if file and file.filename != '':
            filename = file.filename
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        posts.append({
            'type': item_type,
            'title': title,
            'location': location,
            'description': description,
            'image': filename
        })
        return redirect(url_for('browse'))
    
    selected_type = request.args.get('item_type', 'Lost')
    return render_template('report.html', selected_type=selected_type)

@app.route('/browse')
def browse():
    return render_template('browse.html', posts=posts)

@app.route('/delete/<int:index>')
def delete_post(index):
    if 0 <= index < len(posts):
        posts.pop(index)
    return redirect(url_for('browse'))

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit_post(index):
    if request.method == 'POST':
        posts[index] = {
            'type': request.form.get('type'),
            'title': request.form.get('title'),
            'location': request.form.get('location'),
            'description': request.form.get('description'),
            'image': posts[index]['image']
        }
        return redirect(url_for('browse'))
    return render_template('edit.html', post=posts[index], index=index)

if __name__ == '__main__':
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=True)