from flask import *
from database import *
import uuid
public=Blueprint('public',__name__)

@public.route('/')
def home():
	return render_template('index.html')

@public.route('/login',methods=['get','post'])
def login():
	if 'submit' in request.form:
		username=request.form['username']
		password=request.form['password']
		q="select * from login where Email='%s' and Password='%s' and Status='active'"%(username,password)
		print(q)
		res=select(q)
		if res:
			session['Email']=res[0]['Email']
			if res[0]['Usertype']=="admin":
				flash("Login successful")
				return redirect(url_for('admin.admin_home'))
			
			elif res[0]['Usertype']=="representative":	
				q="select * from community where Username='%s'"%(session['Email'])
				out=select(q)
				if out:
					session['rep_id']=out[0]['Comm_id']
				flash("Login successful")
				return redirect(url_for('representative.representative_home'))
			
			elif res[0]['Usertype']=="staff":	
				q="select * from staff where Username='%s'"%(session['Email'])
				out=select(q)
				if out:
					session['Staff_id']=out[0]['Staff_id']
				flash("Login successful")
				return redirect(url_for('staff.staff_home'))

			elif res[0]['Usertype']=="donators":	
				q="select * from donor where Username='%s'"%(session['Email'])
				out=select(q)
				if out:
					session['donor_id']=out[0]['donor_id']
				flash("Login successful")
				return redirect(url_for('donators.donators_home'))
			elif res[0]['Usertype']=="delivery":	
				q="select * from courier where Username='%s'"%(session['Email'])
				out=select(q)
				if out:
					session['cour_id']=out[0]['cour_id']
				flash("Login successful")
				return redirect(url_for('delivery.delivery_home'))
		else:
			flash("Login Failed")	
	return render_template('login.html')	


@public.route('/representative_registration',methods=['get','post'])
def representative_registeration():
	if 'submit' in request.form:
		Community_name=request.form['Community_name']
		Community_city=request.form['Community_city']
		Community_phone=request.form['Community_phone']
		email=request.form['email']
		password=request.form['password']
		image=request.files['image']
		path='static/'+str(uuid.uuid4())+image.filename
		image.save(path)
		qry="insert into login values('%s','%s','representative','inactive')"%(email,password)
		insert(qry)
		q="INSERT INTO `community` VALUES(NULL,'%s','%s','%s','%s','%s','inactice')"%(Community_name,path,email,Community_city,Community_phone)
		q=insert(q)
		if q:
			flash("Registered successfully")
			return redirect(url_for('public.home'))			
	return render_template('representative_registeration.html')


@public.route('/donators_registration',methods=['get','post'])
def donators_registration():
	if 'submit' in request.form:
		donor_fname=request.form['donor_fname']
		donor_lname=request.form['donor_lname']
		donor_city=request.form['donor_city']
		donor_dist=request.form['donor_dist']
		donor_pin=request.form['donor_pin']
		donor_street=request.form['donor_street']
		donor_phone=request.form['donor_phone']
		donor_gender=request.form['donor_gender']
		dob=request.form['dob']
		email=request.form['email']
		password=request.form['password']
		# image=request.files['image']
		# path="/static/"+str(uuid.uuid4())+image.filename
		# image.save(path)
		qry="insert into login values('%s','%s','donators','active')"%(email,password)
		insert(qry)
		q="INSERT INTO `donor` VALUES(NULL,'%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','active')"%(email,donor_fname,donor_lname,donor_city,donor_dist,donor_pin,donor_street,donor_phone,donor_gender,dob)
		q=insert(q)
		if q:
			flash("Registered successfully")
			return redirect(url_for('public.home'))			
	return render_template('donators_registration.html')

# @public.route('/delivery_registration',methods=['get','post'])
# def delivery_registration():
# 	if 'submit' in request.form:
# 		donor_fname=request.form['cour_name']
# 		donor_lname=request.form['courier_phone']
# 		email=request.form['email']
# 		password=request.form['password']
		
# 		qry="insert into login values(null,'%s','%s','delivery','active')"%(email,password)
# 		insert(qry)
# 		q="INSERT INTO `courier` VALUES(NULL,'%s','%s','%s','actice')"%(email,donor_fname,donor_lname)
# 		q=insert(q)
# 		if q:
# 			flash("Registered successfully")
# 			return redirect(url_for('public.home'))			
# 	return render_template('delivery_registration.html')
