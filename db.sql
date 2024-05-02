/*
SQLyog Community v13.1.6 (64 bit)
MySQL - 10.4.27-MariaDB : Database - old_age_home
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`old_age_home` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */;

USE `old_age_home`;

/*Table structure for table `category` */

DROP TABLE IF EXISTS `category`;

CREATE TABLE `category` (
  `cat_id` int(5) NOT NULL AUTO_INCREMENT,
  `cat_name` varchar(10) DEFAULT NULL,
  `category_description` varchar(100) DEFAULT NULL,
  `status` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`cat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `category` */

insert  into `category`(`cat_id`,`cat_name`,`category_description`,`status`) values 
(1,'Evelyn Cur','Necessitatibus aut e','inactive');

/*Table structure for table `community` */

DROP TABLE IF EXISTS `community`;

CREATE TABLE `community` (
  `Comm_id` int(5) NOT NULL AUTO_INCREMENT,
  `Community_name` varchar(25) DEFAULT NULL,
  `image` varchar(500) DEFAULT NULL,
  `Username` varchar(25) DEFAULT NULL,
  `Community_city` varchar(25) DEFAULT NULL,
  `Community_phone` int(15) DEFAULT NULL,
  `Status` varchar(8) DEFAULT NULL,
  PRIMARY KEY (`Comm_id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `community` */

insert  into `community`(`Comm_id`,`Community_name`,`image`,`Username`,`Community_city`,`Community_phone`,`Status`) values 
(1,'Mebin Mathew','https://www.rd.com/wp-content/uploads/2021/01/GettyImages-1175550351.jpg','rep','Kochi',987654310,'inactive'),
(2,'dsfdg','https://www.rd.com/wp-content/uploads/2021/01/GettyImages-1175550351.jpg','repr','dfsd',234567652,'inactive'),
(3,'dfdgfd','https://www.rd.com/wp-content/uploads/2021/01/GettyImages-1175550351.jpg','fgf','fgf',1234567890,'inactive'),
(4,NULL,NULL,NULL,NULL,NULL,NULL),
(5,'Rose Meadow','static/8a313bca-5518-4e2a-929a-7aa755d0beabc1.jpg','sevahyve@mailinator.com','Velit architecto d',1234567890,'inactice'),
(6,'Charissa Guthri','static/77e6bb2b-dc09-4be1-8b4c-06efa2f523e9c2.jpg','xyxewug@mailinator.com','Fuga Fugiat fugia',963852741,'inactice');

/*Table structure for table `courier` */

DROP TABLE IF EXISTS `courier`;

CREATE TABLE `courier` (
  `cour_id` int(5) NOT NULL AUTO_INCREMENT,
  `Username` varchar(25) DEFAULT NULL,
  `cour_name` varchar(10) DEFAULT NULL,
  `courier_phone` int(10) DEFAULT NULL,
  `status` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`cour_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `courier` */

insert  into `courier`(`cour_id`,`Username`,`cour_name`,`courier_phone`,`status`) values 
(1,'delivery','KTDC',789638521,'active');

/*Table structure for table `delivery` */

DROP TABLE IF EXISTS `delivery`;

CREATE TABLE `delivery` (
  `delivery_id` int(5) NOT NULL AUTO_INCREMENT,
  `service_allocation_id` int(5) DEFAULT NULL,
  `date` date DEFAULT NULL,
  `p_status` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`delivery_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `delivery` */

insert  into `delivery`(`delivery_id`,`service_allocation_id`,`date`,`p_status`) values 
(1,1,'2023-02-17','delivered'),
(2,2,'2023-02-17','pending');

/*Table structure for table `donor` */

DROP TABLE IF EXISTS `donor`;

CREATE TABLE `donor` (
  `donor_id` int(5) NOT NULL AUTO_INCREMENT,
  `Username` varchar(20) DEFAULT NULL,
  `donor_fname` varchar(10) DEFAULT NULL,
  `donor_lname` varchar(10) DEFAULT NULL,
  `donor_city` varchar(10) DEFAULT NULL,
  `donor_dist` varchar(10) DEFAULT NULL,
  `donor_pin` int(6) DEFAULT NULL,
  `donor_street` varchar(10) DEFAULT NULL,
  `donor_phone` int(10) DEFAULT NULL,
  `donor_gender` varchar(5) DEFAULT NULL,
  `Dob` varchar(20) DEFAULT NULL,
  `Status` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`donor_id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `donor` */

insert  into `donor`(`donor_id`,`Username`,`donor_fname`,`donor_lname`,`donor_city`,`donor_dist`,`donor_pin`,`donor_street`,`donor_phone`,`donor_gender`,`Dob`,`Status`) values 
(1,'do','dfdg','gfhgf','ghjhj','hjh',0,'hjkj',0,'hjm','0000-00-00','active'),
(2,'myfy@mailinator.com','Jermaine C','May Blackb','Nam maiore','Velit dolo',0,'Esse nulla',1,'Other','1982-12-08','active'),
(3,'danurabil@mailinator','Kaseem Gar','Ivory Leo','Aliquam co','Ducimus au',0,'Aliquam re',1,'Femal','2016-11-06','active'),
(4,'votogehy@mailinator.','Acton Doug','Elton Sali','Ut ipsum v','Nihil cumq',0,'Ut tenetur',2147483647,'Other','1974-01-12','active'),
(5,'kuqimixy@mailinator.','Sylvester ','Ignatius M','Molestiae ','Ex nihil q',123456,'Eu eius qu',2147483647,'Femal','2002-03-23','active'),
(6,'vojac@mailinator.com','Steven Ban','Uma Ma','Quis aliqu','Earum volu',123456,'Consequatu',123456789,'Other','1978-03-08','active');

/*Table structure for table `login` */

DROP TABLE IF EXISTS `login`;

CREATE TABLE `login` (
  `Email` varchar(50) NOT NULL,
  `Password` varchar(50) DEFAULT NULL,
  `Usertype` varchar(20) DEFAULT NULL,
  `Status` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`Email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `login` */

insert  into `login`(`Email`,`Password`,`Usertype`,`Status`) values 
('admin','admin','admin','active'),
('danurabil@mailinator.com','Pa$$w0rd!','donators','active'),
('delivery','delivery','delivery','active'),
('do','do','donators','active'),
('kuqimixy@mailinator.com','qqqqqqq','donators','active'),
('myfy@mailinator.com','Pa$$w0rd!','donators','active'),
('rep','rep','representative','active'),
('sevahyve@mailinator.com','Pa$$w0rd!','representative','inactive'),
('staff','staff','staff','active'),
('vojac@mailinator.com','qqqqqq','donators','active'),
('votogehy@mailinator.com','Pa$$w0rd!','donators','active'),
('xyxewug@mailinator.com','1234567','representative','inactive');

/*Table structure for table `old_ages` */

DROP TABLE IF EXISTS `old_ages`;

CREATE TABLE `old_ages` (
  `old_age_id` int(5) NOT NULL AUTO_INCREMENT,
  `old_age_fname` varchar(10) DEFAULT NULL,
  `old_age_lname` varchar(10) DEFAULT NULL,
  `old_age_city` varchar(10) DEFAULT NULL,
  `old_age_phone` varchar(15) DEFAULT NULL,
  `old_age_gender` varchar(10) DEFAULT NULL,
  `Status` varchar(8) DEFAULT NULL,
  `comm_id` int(5) DEFAULT NULL,
  PRIMARY KEY (`old_age_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `old_ages` */

insert  into `old_ages`(`old_age_id`,`old_age_fname`,`old_age_lname`,`old_age_city`,`old_age_phone`,`old_age_gender`,`Status`,`comm_id`) values 
(1,'dsfdsgaf','fghg','ghgf','987654321','Female','active',1),
(2,'Iris Berg','Sigma Dick','Quia volup','0987321345','Others','active',0);

/*Table structure for table `service_allocation` */

DROP TABLE IF EXISTS `service_allocation`;

CREATE TABLE `service_allocation` (
  `service_allocation_id` int(5) NOT NULL AUTO_INCREMENT,
  `staff_id` int(5) DEFAULT NULL,
  `comm_id` int(5) DEFAULT NULL,
  `courier_id` int(5) DEFAULT NULL,
  `service_selection_id` int(5) DEFAULT NULL,
  `date` date DEFAULT NULL,
  PRIMARY KEY (`service_allocation_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `service_allocation` */

insert  into `service_allocation`(`service_allocation_id`,`staff_id`,`comm_id`,`courier_id`,`service_selection_id`,`date`) values 
(1,1,1,1,2,'2023-02-17'),
(2,1,1,1,2,'2023-02-17');

/*Table structure for table `service_selection` */

DROP TABLE IF EXISTS `service_selection`;

CREATE TABLE `service_selection` (
  `service_selection_id` int(5) NOT NULL AUTO_INCREMENT,
  `donor_id` int(5) DEFAULT NULL,
  `cat_id` int(5) DEFAULT NULL,
  `subcat_id` int(5) DEFAULT NULL,
  `date` date DEFAULT NULL,
  `status` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`service_selection_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `service_selection` */

insert  into `service_selection`(`service_selection_id`,`donor_id`,`cat_id`,`subcat_id`,`date`,`status`) values 
(2,1,1,1,'2023-02-17','delivered'),
(3,1,1,1,'2023-02-17','pending'),
(4,1,1,1,'2023-02-22','pending');

/*Table structure for table `staff` */

DROP TABLE IF EXISTS `staff`;

CREATE TABLE `staff` (
  `Staff_id` int(5) NOT NULL AUTO_INCREMENT,
  `Username` varchar(15) DEFAULT NULL,
  `Staff_fname` varchar(10) DEFAULT NULL,
  `Staff_lname` varchar(10) DEFAULT NULL,
  `Staff_city` varchar(10) DEFAULT NULL,
  `Staff_phone` varchar(15) DEFAULT NULL,
  `Staff_gender` varchar(10) DEFAULT NULL,
  `Status` varchar(8) DEFAULT NULL,
  PRIMARY KEY (`Staff_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `staff` */

insert  into `staff`(`Staff_id`,`Username`,`Staff_fname`,`Staff_lname`,`Staff_city`,`Staff_phone`,`Staff_gender`,`Status`) values 
(1,'staff','Lael','Mccarthy','Sint repel','1','Female','active');

/*Table structure for table `subcategory` */

DROP TABLE IF EXISTS `subcategory`;

CREATE TABLE `subcategory` (
  `subcat_id` int(5) NOT NULL AUTO_INCREMENT,
  `subcat_name` varchar(10) DEFAULT NULL,
  `cat_id` int(5) DEFAULT NULL,
  `subcategory_description` varchar(100) DEFAULT NULL,
  `status` varchar(25) DEFAULT NULL,
  PRIMARY KEY (`subcat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `subcategory` */

insert  into `subcategory`(`subcat_id`,`subcat_name`,`cat_id`,`subcategory_description`,`status`) values 
(1,'Rogan Wynn',1,'Inventore dolores vo','inactive');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
