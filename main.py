from flask import Flask
from public import public
from staff import staff
from donators import donators
from delivery import delivery
from admin import admin
from representative import representative

app=Flask(__name__)
app.secret_key="zzz"
app.register_blueprint(public)
app.register_blueprint(admin,url_prefix='/admin')
app.register_blueprint(representative,url_prefix='/representative')
app.register_blueprint(staff,url_prefix='/staff')
app.register_blueprint(donators,url_prefix='/donators')
app.register_blueprint(delivery,url_prefix='/delivery')
app.run(debug=True,port=5010)