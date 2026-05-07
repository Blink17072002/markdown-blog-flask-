from flask import render_template
import markdown

from app import app, db
from app.models import PostModel
from app.forms import PostForm


@app.route('/', methods=['GET', 'POST'])
def index():
    form = PostForm()
    html_output = None
    if form.validate_on_submit():
        html_output = markdown.markdown(form.post.data)
        markdown_post = PostModel(post=form.post.data, html_output=html_output)
        db.session.add(markdown_post)
        db.session.commit()
        # return redirect(url_for('index'))
    # markdown_to_html = PostModel.query.order_by(PostModel.html_output).first()
    return render_template('index.html', form=form, html_output=html_output)