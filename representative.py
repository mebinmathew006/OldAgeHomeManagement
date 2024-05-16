from flask import *
from database import *
import uuid

representative=Blueprint('representative',__name__)

@representative.route('/representative_home')
def representative_home():
	return render_template('representative_home.html')

@representative.route('/representative_add_oldage',methods=['get','post'])
def representative_add_oldage():
	data={}
	qry="select * from old_ages"
	data['old_ages']=select(qry)
	if 'submit' in request.form:
		old_age_fname=request.form['old_age_fname']
		old_age_lname=request.form['old_age_lname']
		old_age_city=request.form['old_age_city']
		old_age_phone=request.form['old_age_phone']
		old_age_gender=request.form['old_age_gender']
		qry=" INSERT INTO `old_ages` VALUES(NULL,'%s','%s','%s','%s','%s','%s','active')"%(old_age_fname,old_age_lname,old_age_city,old_age_phone,old_age_gender,session['rep_id'])
		insert(qry)
		return redirect(url_for('representative.representative_add_oldage'))
	return render_template('representative_add_oldage.html',data=data)


@representative.route('/rep_update_old_age',methods=['get','post'])
def rep_update_old_age():
	data={}
	old_age_id=request.args['old_age_id']
	qry="select * from old_ages where old_age_id='%s'"%(old_age_id)
	data['up']=select(qry)
	if 'update' in request.form:
		old_age_fname=request.form['old_age_fname']
		old_age_lname=request.form['old_age_lname']
		old_age_city=request.form['old_age_city']
		old_age_phone=request.form['old_age_phone']
		old_age_gender=request.form['old_age_gender']
		q="update  `old_ages` set old_age_fname='%s',old_age_lname='%s',old_age_city='%s',old_age_phone='%s',old_age_gender='%s' where old_age_id='%s'"%(old_age_fname,old_age_lname,old_age_city,old_age_phone,old_age_gender,old_age_id)
		a=update(q)
		if a:
			flash("Updated Successfully")
			return redirect(url_for('representative.representative_add_oldage'))
	return render_template('representative_update_oldage.html',data=data)		

@representative.route('/rep_change_status_of_old_age',methods=['get','post'])
def rep_change_status_of_old_age():
	data={}
	if 'action' in request.args:
		action=request.args['action']
		old_age_id=request.args['old_age_id']
	else:
		action=None
	if action=='inactive':
		qry="UPDATE `old_ages` SET `Status`='inactive' WHERE `old_age_id`='%s'"%(old_age_id)
		update(qry)
		flash("Updated Successfully")
		return redirect(url_for('representative.representative_add_oldage'))
	if action=='active':
		qry="UPDATE `old_ages` SET `Status`='active' WHERE `old_age_id`='%s'"%(old_age_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('representative.representative_add_oldage'))
	return render_template('representative_add_oldage.html',data=data)	

@representative.route('/representative_view_donations',methods=['get','post'])
def representative_view_donations():
	data={}
	q="SELECT * FROM `service_selection` INNER JOIN `service_allocation` USING(`service_selection_id`) INNER JOIN `category` USING(cat_id) INNER JOIN `subcategory` USING(subcat_id) WHERE `comm_id`='%s'"%(session['rep_id'])
	res=select(q)
	data['donations']=res
	return render_template('representative_view_donations.html',data=data)

@representative.route('/representative_view_profile',methods=['get','post'])
def representative_view_profile():
	data={}
	q="SELECT * FROM `community` WHERE `Comm_id`='%s'"%(session['rep_id'])
	res=select(q)
	data['profile']=res
	return render_template('representative_view_profile.html',data=data)	