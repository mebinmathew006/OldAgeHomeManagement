from flask import *
from database import *
import uuid

donators=Blueprint('donators',__name__)

@donators.route('/donators_home')
def donators_home():
	return render_template('donators_home.html')

@donators.route('/donators_view_profile',methods=['get','post'])
def donators_view_profile():
	data={}
	q="SELECT * FROM `donor` WHERE `donor_id`='%s'"%(session['donor_id'])
	res=select(q)
	data['profile']=res
	return render_template('donators_view_profile.html',data=data)		


@donators.route('/donators_view_oldage_rep',methods=['get','post'])
def donators_view_oldage_rep():
	data={}
	q="select * from community"
	res=select(q)
	data['community']=res
	return render_template('donators_view_oldage_rep.html',data=data)

@donators.route('/donators_view_oldage',methods=['get','post'])
def donators_view_oldage():
	data={}
	Comm_id=request.args['Comm_id']
	q="SELECT * FROM old_ages INNER JOIN `community` USING(`Comm_id`) where Comm_id='%s'"%(Comm_id)
	res=select(q)
	data['old_ages']=res
	return render_template('donators_view_oldage.html',data=data)			

@donators.route('/donators_view_cateogry',methods=['get','post'])
def donators_view_cateogry():
	data={}
	qry="select * from category"
	data['category']=select(qry)
	return render_template('donators_view_cateogory.html',data=data)

@donators.route('/donators_view_subcateogry',methods=['get','post'])
def donators_view_subcateogry():
	data={}
	qry="select * from subcategory"
	data['subcategory']=select(qry)
	return render_template('donators_view_subcateogry.html',data=data)			

@donators.route('/donators_send_donations',methods=['get','post'])
def donators_send_donations():
	data={}
	qry="select * from subcategory"
	data['subcategory']=select(qry)
	qry="select * from category"
	data['category']=select(qry)
	if "sub_sendcat" in request.form:
		cat_id=request.form['cat_id']
		subcat_id=request.form['subcat_id']
		qry="INSERT INTO `service_selection` VALUES(NULL,'%s','%s','%s',CURDATE(),'pending')"%(session['donor_id'],cat_id,subcat_id)
		insert(qry)
		flash("Request Registered successfully")
		return redirect(url_for('donators.donators_home'))
	return render_template('donators_send_donations.html',data=data)			