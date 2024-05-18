from flask import *
from database import *
import uuid

delivery=Blueprint('delivery',__name__)

@delivery.route('/delivery_home')
def delivery_home():
	return render_template('delivery_home.html')


@delivery.route('/delivery_view_profile',methods=['get','post'])
def delivery_view_profile():
	data={}
	q="SELECT * FROM `courier` WHERE `cour_id`='%s'"%(session['cour_id'])
	res=select(q)
	data['profile']=res
	return render_template('delivery_view_profile.html',data=data)	

@delivery.route('/delivery_view_assigned_order',methods=['get','post'])
def delivery_view_assigned_order():
	data={}
	q="SELECT * FROM `delivery` INNER JOIN `service_allocation` USING(`service_allocation_id`) INNER JOIN `service_selection` USING(`service_selection_id`) INNER JOIN `category` USING(cat_id) INNER JOIN `community` USING(Comm_id) INNER JOIN `donor` USING(donor_id)  WHERE `courier_id`='%s'"%(session['cour_id'])
	res=select(q)
	data['assign']=res
	if 'action' in request.args:
		action=request.args['action']
		service_selection_id=request.args['service_selection_id']
		delivery_id=request.args['delivery_id']
	else:
		action=None
	if action=='deliverd':
		qry="UPDATE `delivery` SET `p_status`='delivered' WHERE `delivery_id`='%s'"%(delivery_id)
		update(qry)
		q="UPDATE `service_selection` SET `status`='delivered' WHERE `service_selection_id`='%s'"%(service_selection_id)
		update(q)
	return render_template('delivery_view_assigned_order.html',data=data)	