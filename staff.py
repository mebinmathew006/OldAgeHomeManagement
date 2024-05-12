from flask import *
from database import *
import uuid

staff=Blueprint('staff',__name__)

@staff.route('/staff_home')
def staff_home():
	return render_template('staff_home.html')

@staff.route('/staff_view_profile',methods=['get','post'])
def staff_view_profile():
	data={}
	q="SELECT * FROM `staff` WHERE `Staff_id`='%s'"%(session['Staff_id'])
	res=select(q)
	data['profile']=res
	return render_template('staff_view_profile.html',data=data)	

@staff.route('/staff_view_oldage_rep',methods=['get','post'])
def staff_view_oldage_rep():
	data={}
	q="select * from community"
	res=select(q)
	data['community']=res
	return render_template('staff_view_oldage_rep.html',data=data)


@staff.route('/staff_view_oldage',methods=['get','post'])
def staff_view_oldage():
	data={}
	Comm_id=request.args['Comm_id']
	q="SELECT * FROM old_ages INNER JOIN `community` USING(`Comm_id`) where Comm_id='%s'"%(Comm_id)
	res=select(q)
	data['old_ages']=res
	
	return render_template('staff_view_oldage.html',data=data)

@staff.route('/staff_change_status_of_oldage_rep',methods=['get','post'])
def staff_change_status_of_oldage_rep():
	data={}
	if 'action' in request.args:
		action=request.args['action']
		Comm_id=request.args['Comm_id']
	else:
		action=None
	if action=='inactive':
		qry="UPDATE `community` SET `Status`='inactive' WHERE `Comm_id`='%s'"%(Comm_id)
		update(qry)
		qry="UPDATE `login` SET `Status`='inactive' WHERE `Email`=(select Username from community where Comm_id='%s')"%(Comm_id)
		update(qry)
		flash("Updated Successfully")
		return redirect(url_for('staff.staff_view_oldage_rep'))
	if action=='active':
		qry="UPDATE `community` SET `Status`='active' WHERE `Comm_id`='%s'"%(Comm_id)
		update(qry)
		qry="UPDATE `login` SET `Status`='active' WHERE `Email`=(select Username from community where Comm_id='%s')"%(Comm_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('staff.staff_view_oldage_rep'))
	return render_template('staff_view_oldage.html',data=data)
	

@staff.route('/staff_change_status_of_old_age',methods=['get','post'])
def staff_change_status_of_old_age():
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
		return redirect(url_for('staff.staff_change_status_of_old_age'))
	if action=='active':
		qry="UPDATE `old_ages` SET `Status`='active' WHERE `old_age_id`='%s'"%(old_age_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('staff.staff_change_status_of_old_age'))
	return render_template('staff_view_oldage.html',data=data)	


@staff.route('/staff_view_donations',methods=['get','post'])
def staff_view_donations():
	data={}
	q="SELECT  category.*,service_selection.*,subcategory.*,service_selection.status AS s_status FROM service_selection INNER JOIN `category` USING(cat_id) INNER JOIN `subcategory` USING(subcat_id)"
	res=select(q)
	data['donations']=res
	return render_template('staff_view_donations.html',data=data)

@staff.route('/staff_view_user_details',methods=['get','post'])
def staff_view_user_details():
	data={}
	donor_id=request.args['donor_id']
	q="SELECT * FROM `donor` WHERE `donor_id`='%s'"%(donor_id)
	res=select(q)
	data['donor']=res
	return render_template('staff_view_user_details.html',data=data)

@staff.route('/staff_assign_donations',methods=['get','post'])
def staff_assign_donations():
	data={}
	service_selection_id=request.args['service_selection_id']
	q="SELECT * FROM courier"
	res=select(q)
	data['courier']=res
	q="SELECT * FROM community"
	res=select(q)
	data['community']=res
	if "sub_assign" in request.form:
		cour_id=request.form['cour_id']
		rep_id=request.form['rep_id']
		qq="INSERT INTO `service_allocation` VALUES(NULL,'%s','%s','%s','%s',CURDATE())"%(session['Staff_id'],rep_id,cour_id,service_selection_id)
		alocid=insert(qq)
		qw="INSERT INTO `delivery` VALUES(NULL,'%s',CURDATE(),'pending')"%(alocid)
		insert(qw)
		qry="UPDATE `service_selection` SET `status`='assigned' WHERE `service_selection_id`='%s'"%(service_selection_id)
		update(qry)
		return redirect(url_for('staff.staff_view_donations'))
	return render_template('staff_assign_donations.html',data=data)