from flask import *
from database import *
import uuid

admin=Blueprint('admin',__name__)

@admin.route('/admin_home')
def admin_home():
	return render_template('admin_home.html')

@admin.route('/admin_add_staff',methods=['get','post'])
def admin_add_staff():
	data={}
	qry="select * from staff"
	data['staff']=select(qry)
	if 'submit' in request.form:
		firstname=request.form['firstname']
		lastname=request.form['lastname']
		city=request.form['city']
		phone=request.form['phone']
		email=request.form['email']
		gender=request.form['gender']
		password=request.form['password']
		q="INSERT INTO `login` VALUES ( '%s','%s','staff','active')"%(email,password)
		lid=insert(q)
		qry=" INSERT INTO `staff` VALUES(NULL,'%s','%s','%s','%s','%s','%s','active')"%(email,firstname,lastname,city,phone,gender)
		insert(qry)
		return redirect(url_for('admin.admin_add_staff'))
	return render_template('admin_add_staff.html',data=data)	

@admin.route('/admin_update_staff',methods=['get','post'])
def admin_update_staff():
	data={}
	staff_id=request.args['staff_id']
	qry="select * from staff where Staff_id='%s'"%(staff_id)
	data['up']=select(qry)
	if 'update' in request.form:
		firstname=request.form['firstname']
		lastname=request.form['lastname']
		city=request.form['city']
		phone=request.form['phone']
		gender=request.form['gender']
		q="update  `staff` set Staff_fname='%s',Staff_lname='%s',Staff_city='%s',Staff_phone='%s',Staff_gender='%s' where Staff_id='%s'"%(firstname,lastname,city,phone,gender,staff_id)
		a=update(q)
		if a:
			flash("Updated Successfully")
			return redirect(url_for('admin.admin_add_staff'))
	return render_template('admin_update_staff.html',data=data)	



@admin.route('/admin_change_status_of_staff',methods=['get','post'])
def admin_change_status_of_staff():
	data={}
	if 'action' in request.args:
		action=request.args['action']
		staff_id=request.args['staff_id']
	else:
		action=None
	if action=='inactive':
		qry="UPDATE `staff` SET `Status`='inactive' WHERE `Staff_id`='%s'"%(staff_id)
		update(qry)
		qry="UPDATE `login` SET `Status`='inactive' WHERE `Email`=(select Username from staff where Staff_id='%s')"%(staff_id)
		update(qry)
		flash("Updated Successfully")
		return redirect(url_for('admin.admin_add_staff'))
	if action=='active':
		qry="UPDATE `staff` SET `Status`='active' WHERE `Staff_id`='%s'"%(staff_id)
		update(qry)
		qry="UPDATE `login` SET `Status`='active' WHERE `Email`=(select Username from staff where Staff_id='%s')"%(staff_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('admin.admin_add_staff'))
	return render_template('admin_add_staff.html',data=data)	


@admin.route('/admin_view_oldage_rep',methods=['get','post'])
def admin_view_oldage_rep():
	data={}
	q="select * from community"
	res=select(q)
	data['community']=res
	return render_template('admin_view_oldage_rep.html',data=data)

@admin.route('/admin_change_status_of_oldage_rep',methods=['get','post'])
def admin_change_status_of_oldage_rep():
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
		return redirect(url_for('admin.admin_view_oldage_rep'))
	if action=='active':
		qry="UPDATE `community` SET `Status`='active' WHERE `Comm_id`='%s'"%(Comm_id)
		update(qry)
		qry="UPDATE `login` SET `Status`='active' WHERE `Email`=(select Username from community where Comm_id='%s')"%(Comm_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('admin.admin_view_oldage_rep'))
	return render_template('admin_view_oldage_rep.html',data=data)


@admin.route('/admin_view_oldage',methods=['get','post'])
def admin_view_oldage():
	data={}
	Comm_id=request.args['Comm_id']
	q="SELECT * FROM old_ages INNER JOIN `community` USING(`Comm_id`) where Comm_id='%s'"%(Comm_id)
	res=select(q)
	data['old_ages']=res
	return render_template('admin_view_oldage.html',data=data)	


@admin.route('/admin_add_category',methods=['get','post'])
def admin_add_category():
	data={}
	qry="select * from category"
	data['category']=select(qry)
	if 'sub_cat' in request.form:
		cat_name=request.form['cat_name']
		category_description=request.form['category_description']
		q="INSERT INTO `category` VALUES(NULL,'%s','%s','active')"%(cat_name,category_description)
		insert(q)
		return redirect(url_for('admin.admin_add_category'))
	return render_template('admin_add_category.html',data=data)	


@admin.route('/admin_change_status_of_category',methods=['get','post'])
def admin_change_status_of_category():
	data={}
	if 'action' in request.args:
		action=request.args['action']
		cat_id=request.args['cat_id']
	else:
		action=None
	if action=='inactive':
		qry="UPDATE `category` SET `status`='inactive' WHERE `cat_id`='%s'"%(cat_id)
		update(qry)
		qry="UPDATE `subcategory` SET `status`='inactive' WHERE `cat_id`='%s'"%(cat_id)
		update(qry)
		flash("Updated Successfully")
		return redirect(url_for('admin.admin_add_category'))
	if action=='active':
		qry="UPDATE `category` SET `status`='active' WHERE `cat_id`='%s'"%(cat_id)
		update(qry)
		qry="UPDATE `subcategory` SET `status`='active' WHERE `cat_id`='%s'"%(cat_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('admin.admin_add_category'))
	return render_template('admin_add_category.html',data=data)


@admin.route('/admin_add_sub_category',methods=['get','post'])
def admin_add_sub_category():
	data={}
	qry="select * from category"
	data['category']=select(qry)
	qry="select * from subcategory"
	data['subcategory']=select(qry)
	if 'sub_subcat' in request.form:
		cat_name=request.form['cat_name']
		category_description=request.form['category_description']
		cat_id=request.form['cat_id']
		q="INSERT INTO `subcategory` VALUES(NULL,'%s','%s','%s','active')"%(cat_name,cat_id,category_description)
		insert(q)
		return redirect(url_for('admin.admin_add_sub_category'))
	return render_template('admin_add_sub_category.html',data=data)	

@admin.route('/admin_change_status_of_sub_category',methods=['get','post'])
def admin_change_status_of_sub_category():
	data={}
	if 'action' in request.args:
		action=request.args['action']
		subcat_id=request.args['subcat_id']
	else:
		action=None
	if action=='inactive':
		qry="UPDATE `subcategory` SET `status`='inactive' WHERE `subcat_id`='%s'"%(subcat_id)
		update(qry)
		flash("Updated Successfully")
		return redirect(url_for('admin.admin_add_sub_category'))
	if action=='active':
		qry="UPDATE `subcategory` SET `status`='active' WHERE `subcat_id`='%s'"%(subcat_id)
		update(qry)
		flash("Updated Successfully")    
		return redirect(url_for('admin.admin_add_sub_category'))
	return render_template('admin_add_sub_category.html',data=data)	


@admin.route('/admin_view_registered_user',methods=['get','post'])
def admin_view_registered_user():
	data={}
	q="SELECT * FROM donor"
	res=select(q)
	data['donor']=res
	return render_template('admin_view_registered_user.html',data=data)	


@admin.route('/admin_view_donations',methods=['get','post'])
def admin_view_donations():
	data={}
	donor_id=request.args['donor_id']
	q="SELECT * FROM `service_selection` INNER JOIN `category` USING(cat_id) INNER JOIN `subcategory` USING(subcat_id) WHERE donor_id='%s'"%(donor_id)
	res=select(q)
	data['donations']=res
	return render_template('admin_view_donations.html',data=data)	
