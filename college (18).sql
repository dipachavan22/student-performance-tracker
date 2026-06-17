-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 22, 2025 at 09:37 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `college`
--

-- --------------------------------------------------------

--
-- Table structure for table `addfaculties`
--

CREATE TABLE `addfaculties` (
  `id` int(11) NOT NULL,
  `FirstName` varchar(100) NOT NULL,
  `MiddleName` varchar(100) DEFAULT NULL,
  `LastName` varchar(100) NOT NULL,
  `Gender` enum('Male','Female','Other') NOT NULL,
  `DateOfBirth` date NOT NULL,
  `Age` int(11) DEFAULT NULL,
  `Email` varchar(150) NOT NULL,
  `PhoneNo` varchar(15) NOT NULL,
  `Password` varchar(255) NOT NULL,
  `Designation` int(5) NOT NULL,
  `Department` int(5) NOT NULL,
  `Street` varchar(150) DEFAULT NULL,
  `City` varchar(100) DEFAULT NULL,
  `Pincode` varchar(10) DEFAULT NULL,
  `Photo` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `addfaculties`
--

INSERT INTO `addfaculties` (`id`, `FirstName`, `MiddleName`, `LastName`, `Gender`, `DateOfBirth`, `Age`, `Email`, `PhoneNo`, `Password`, `Designation`, `Department`, `Street`, `City`, `Pincode`, `Photo`) VALUES
(1, 'Amit ', 'Rajesh', 'Kulkarni', 'Male', '1985-11-20', 35, 'Amit@gmail.com', '9373024301', 'Amit@1990', 2, 6, 'Kesnand', 'Pune', '412207', 'faculty_1.png'),
(2, 'Rohan', 'Suresh', 'Patil', 'Male', '1992-06-15', 33, 'rohanpatil@gmail.com', '9373024310', 'Rohan@92', 1, 1, 'Baner', 'Pune', '411045', 'faculty_2.png'),
(3, 'Karan', 'Mahadev', 'Desai', 'Male', '1995-09-20', 30, 'karandesai@gmail.com', '9373024303', '123', 1, 2, 'Wakad', 'Pune', '411057', 'faculty_3.png'),
(4, 'Sneha', 'Prakash', 'Joshi', 'Female', '1998-03-10', 27, 'snehajoshi@gmail.com', '9373024304', 'Sneha@98', 1, 4, 'Kothrud', 'Pune', '411038', 'faculty_4.png'),
(5, 'Priya', 'Manoj', 'Bhosale', 'Female', '1999-07-25', 26, 'priyabhosale@gmail.com', '9373024305', 'Priya#99', 1, 3, 'Pimpri', 'Pune', '411018', 'faculty_5.png'),
(6, 'Sagar', 'Ramesh', 'Shinde', 'Male', '1991-01-08', 34, 'sagar@gmail.com', '9373024306', 'Sagar@91', 3, 1, 'Hadapsar', 'Pune', '411028', 'faculty_6.png'),
(7, 'Tejas', 'Arun', 'Jadhav', 'Male', '1993-11-19', 31, 'tejasjadhav@gmail.com', '9373024307', 'Tejas@93', 3, 1, 'Aundh', 'Pune', '411007', 'faculty_7.png'),
(8, 'Nikhil', 'Vijay', 'Pawar', 'Male', '1996-04-04', 29, 'nikhilpawar@gmail.com', '9373024308', 'Nikhil@96', 3, 1, 'Karve Nagar', 'Pune', '411052', 'faculty_8.png'),
(9, 'Neha', 'Suresh', 'Gawade', 'Female', '1995-03-15', 30, 'nehagawade@gmail.com', '9373024312', '123Neha@95', 3, 1, 'Wakad', 'Pune', '411057', 'faculty_9.png'),
(10, 'Priyanka', 'Ramesh', 'Chavan', 'Female', '1998-10-22', 27, 'priyanka.chavan@gmail.com', '9373024313', 'Priya@98', 3, 1, 'Baner', 'Pune', '411045', 'faculty_10.png'),
(11, 'Aditya', 'Pravin', 'Patil', 'Male', '1997-08-22', 28, 'adityapatil@gmail.com', '9373024309', 'Aditya@97', 3, 2, 'Bavdhan', 'Pune', '411021', 'faculty_11.png'),
(12, 'Ritesh', 'Nandkumar', 'More', 'Male', '1994-02-13', 31, 'riteshmore@gmail.com', '9373024310', 'Ritesh@94', 3, 2, 'Nigdi', 'Pune', '411044', 'faculty_12.png'),
(13, 'Sameer', 'Harish', 'Deshmukh', 'Male', '1998-05-29', 27, 'sameerdeshmukh@gmail.com', '937302431', 'Sameer@98', 3, 2, 'Kharadi', 'Pune', '411014', 'faculty_13.png'),
(14, 'Aarti', 'Vishal', 'Patankar', 'Female', '1994-07-07', 31, 'aartipatankar@gmail.com', '9373024316', 'Aarti@94', 3, 2, 'Warje', 'Pune', '411058', 'faculty_14.png'),
(15, 'Sneha', 'Anil', 'Jagtap', 'Female', '1996-05-18', 29, 'snehajagtap@gmail.com', '9373024317', 'Sneha@96', 3, 2, 'Shivajinagar', 'Pune', '411005', 'faculty_15.png'),
(16, 'Manasi', 'Pramod', 'More', 'Female', '1998-03-20', 27, 'manasi.more@gmail.com', '9373024318', 'Manasi@98', 3, 4, 'Karve Nagar', 'Pune', '411052', 'faculty_16.png'),
(17, 'Pooja', 'Kiran', 'Desai', 'Female', '1999-12-26', 26, 'poojadesai@gmail.com', '9373024319', 'Pooja@99', 3, 4, 'Kharadi', 'Pune', '411014', 'faculty_17.png'),
(18, 'Kavita', 'Rohan', 'Sawant', 'Female', '1997-01-14', 28, 'kavitasawant@gmail.com', '9373024320', 'Kavita@97', 3, 4, 'Aundh', 'Pune', '411007', 'faculty_18.png'),
(19, 'Shruti', 'Ashok', 'Gaikwad', 'Female', '1998-12-11', 26, 'shruti.gaikwad@gmail.com', '9373024323', 'Shruti@98', 3, 4, 'Viman Nagar', 'Pune', '411014', 'faculty_19.png'),
(20, 'Akshay', 'Sanjay', 'Pawar', 'Male', '1993-06-09', 32, 'akshay.pawar@gmail.com', '9373024321', 'Akshay@93', 3, 4, 'Hinjewadi', 'Pune', '411057', 'faculty_20.png'),
(21, 'Omkar', 'Deepak', 'Chitale', 'Male', '1999-04-03', 26, 'omkarchitale@gmail.com', '9373024322', 'Omkar@99', 3, 4, 'Balewadi', 'Pune', '411045', 'faculty_21.png'),
(22, 'Tushar', 'Prakash', 'Mane', 'Male', '1994-09-18', 31, 'tushar.mane@gmail.com', '9373024324', 'Tushar@94', 3, 3, 'Lohegaon', 'Pune', '411047', 'faculty_22.png'),
(23, 'Shubham', 'Uday', 'Naik', 'Male', '1997-02-17', 28, 'prathamesh.naik@gmail.com', '9373024325', 'Pratham@97', 3, 3, 'Pimpri', 'Pune', '411018', 'faculty_23.png'),
(24, 'Komal', 'Raju', 'Jadhav', 'Female', '1996-11-12', 28, 'komal.jadhav@gmail.com', '9373024326', 'Komal@96', 3, 3, 'Dhankawadi', 'Pune', '411043', 'faculty_24.png'),
(25, 'Tanvi', 'Shirish', 'Kulkarni', 'Female', '1999-09-23', 26, 'tanvi.kulkarni@gmail.com', '9373024327', 'Tanvi@99', 3, 3, 'Baner', 'Pune', '411045', 'faculty_25.png'),
(26, 'Rucha', 'Ganesh', 'Deshpande', 'Female', '1995-01-06', 30, 'rucha.deshpande@gmail.com', '9373024328', 'Rucha@95', 3, 3, 'Bavdhan', 'Pune', '411021', 'faculty_26.png'),
(29, 'snehal', 'namdev', 'jadhav', 'Female', '2004-05-08', 22, 'snehaljadhav852004@gmail.com', '9921333538', 'snehal123', 3, 4, 'rajarampuri', 'kolhapur', '  411069', 'faculty_29.png');

-- --------------------------------------------------------

--
-- Table structure for table `addsubject`
--

CREATE TABLE `addsubject` (
  `id` int(11) NOT NULL,
  `SubjectName` varchar(50) NOT NULL,
  `Description` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `addsubject`
--

INSERT INTO `addsubject` (`id`, `SubjectName`, `Description`) VALUES
(1, 'Principle of Management', 'BBA sem-I'),
(2, 'Business communication', 'BBA sem-I'),
(3, 'Finance Acountancy', 'BBA sem-I'),
(4, 'Computer Application in Business  ', 'BBA sem-II'),
(5, 'Business Maths', 'BBA sem-II'),
(6, 'Micro-Economics', 'BBA sem-II'),
(7, 'Marketing Management', 'BBA sem-III'),
(8, 'Organization Behavior ', 'BBA sem-III'),
(9, 'Quotative Technics ', 'BBA sem-III'),
(10, 'Cost Accountance ', 'BBA sem-IV'),
(11, 'HR Management', 'BBA sem-IV'),
(12, 'Business Environment ', 'BBA sem-IV'),
(13, 'Business Low', 'BBA sem-V'),
(14, 'Financial Management', 'BBA sem-V'),
(15, 'Strategy management', 'BBA sem-V'),
(16, 'Production Open Managment', 'BBA sem-VI'),
(17, 'Management Information System', 'BBA sem-VI'),
(18, 'Business Ethics & Corporate Governance', 'BBA sem-VI'),
(19, 'Computer Fundamentals', 'BCA sem-I'),
(20, 'Programming in C', 'BCA sem-I'),
(21, 'Mathematics for Computer Science', 'BCA sem-I'),
(22, 'Data Structures using C', 'BCA sem-II'),
(23, 'Database Management System', 'BCA sem-II'),
(24, 'Computer Organization & Architecture', 'BCA sem-II'),
(25, 'Object Oriented Programming using C++', 'BCA sem-III'),
(26, 'Operating System', 'BCA sem-III'),
(27, 'Software Engineering', 'BCA sem-III'),
(28, 'Java Programming', 'BCA sem-IV'),
(29, 'Computer Networks', 'BCA sem-IV'),
(30, 'Web Technology', 'BCA sem-IV'),
(31, 'Python Programming', 'BCA sem-V'),
(32, 'Data Communication and Networking', 'BCA sem-V'),
(33, 'System Analysis and Design', 'BCA sem-V'),
(34, 'Cloud Computing', 'BCA sem-VI'),
(35, 'Mobile Application Development', 'BCA sem-VI'),
(36, 'Project Work / Internship', 'BCA sem-VI'),
(37, 'Introduction to Microbiology', 'B.Sc Microbiology sem-I'),
(38, 'Cell Biology', 'B.Sc Microbiology sem-I'),
(39, 'Biochemistry', 'B.Sc Microbiology sem-I'),
(40, 'Microbial Physiology', 'B.Sc Microbiology sem-II'),
(41, 'Genetics and Molecular Biology', 'B.Sc Microbiology sem-II'),
(42, 'Environmental Microbiology', 'B.Sc Microbiology sem-II'),
(43, 'Immunology', 'B.Sc Microbiology sem-III'),
(44, 'Microbial Genetics', 'B.Sc Microbiology sem-III'),
(45, 'Industrial Microbiology', 'B.Sc Microbiology sem-III'),
(46, 'Medical Microbiology', 'B.Sc Microbiology sem-IV'),
(47, 'Microbial Enzymology', 'B.Sc Microbiology sem-IV'),
(48, 'Recombinant DNA Technology', 'B.Sc Microbiology sem-IV'),
(49, 'Food and Dairy Microbiology', 'B.Sc Microbiology sem-V'),
(50, 'Agricultural Microbiology', 'B.Sc Microbiology sem-V'),
(51, 'Immunotechnology', 'B.Sc Microbiology sem-V'),
(52, 'Medical Laboratory Technology', 'B.Sc Microbiology sem-VI'),
(53, 'Environmental and Industrial Biotechnology', 'B.Sc Microbiology sem-VI'),
(54, 'Project Work / Seminar', 'B.Sc Microbiology sem-VI'),
(55, 'Fundamentals of Fashion Design', 'B.Sc Fashion Design sem-I'),
(56, 'Textile Science', 'B.Sc Fashion Design sem-I'),
(57, 'Elements of Design', 'B.Sc Fashion Design sem-I'),
(58, 'Fashion Illustration and Design', 'B.Sc Fashion Design sem-II'),
(59, 'Garment Construction Techniques', 'B.Sc Fashion Design sem-II'),
(60, 'Fabric Manufacturing and Finishing', 'B.Sc Fashion Design sem-II'),
(61, 'Pattern Making and Draping', 'B.Sc Fashion Design sem-III'),
(62, 'Fashion Marketing and Merchandising', 'B.Sc Fashion Design sem-III'),
(63, 'Apparel Production Management', 'B.Sc Fashion Design sem-III'),
(64, 'Fashion Forecasting and Trend Analysis', 'B.Sc Fashion Design sem-V'),
(65, 'Apparel Costing and Export Management', 'B.Sc Fashion Design sem-V'),
(66, 'Portfolio Development', 'B.Sc Fashion Design sem-V'),
(67, 'Fashion Entrepreneurship and Business Management', 'B.Sc Fashion Design sem-VI'),
(68, 'Sustainable Fashion and Textile Design', 'B.Sc Fashion Design sem-VI'),
(69, 'Major Project / Internship', 'B.Sc Fashion Design sem-VI'),
(70, 'Advanced Pattern Making', 'B.Sc Fashion Design sem-IV'),
(71, 'Fashion CAD (Computer Aided Design)', 'B.Sc Fashion Design sem-IV'),
(72, 'Textile Testing and Quality Control', 'B.Sc Fashion Design sem-IV');

-- --------------------------------------------------------

--
-- Table structure for table `assignmentmaster`
--

CREATE TABLE `assignmentmaster` (
  `id` int(11) NOT NULL,
  `DepartmentName` varchar(100) NOT NULL,
  `Year` varchar(50) NOT NULL,
  `SemesterName` varchar(50) NOT NULL,
  `Division` varchar(50) NOT NULL,
  `ExamType` varchar(50) NOT NULL,
  `Subject` varchar(100) NOT NULL,
  `AssignmentImage` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `assignmentmaster`
--

INSERT INTO `assignmentmaster` (`id`, `DepartmentName`, `Year`, `SemesterName`, `Division`, `ExamType`, `Subject`, `AssignmentImage`) VALUES
(1, 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Internal', 'Principle of Management', 'WhatsApp Image 2025-10-07 at 11.54.58 AM.jpeg'),
(2, 'Bachelor of Computer Application', '1st Year', 'I', 'A', 'Theory', 'Finance Acountancy', 'WhatsApp Image 2025-10-07 at 11.54.58 AM.jpeg'),
(3, 'Bachelor of Science in Microbiology', '1st Year', 'II', 'A', 'Practical', 'Computer Application in Business  ', 'WhatsApp Image 2025-10-07 at 11.54.58 AM.jpeg'),
(4, 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Theory', 'Finance Acountancy', 'WhatsApp Image 2025-10-07 at 11.54.58 AM.jpeg'),
(5, 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Practical', 'Cost Accountance ', 'WhatsApp Image 2025-10-07 at 11.54.58 AM.jpeg');

-- --------------------------------------------------------

--
-- Table structure for table `carousel`
--

CREATE TABLE `carousel` (
  `id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `image_path` varchar(500) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `carousel`
--

INSERT INTO `carousel` (`id`, `title`, `image_path`, `created_at`) VALUES
(1, 'fgJDSBH<<JDMHFKJDDB<VNS DHFHDGBNSD VNBDJHBN', 'ltr/Carousel/bba.png', '2025-10-31 08:28:40'),
(2, 'fruits sweets ', 'ltr/Carousel/fruit.jpg', '2025-10-31 08:29:26');

-- --------------------------------------------------------

--
-- Table structure for table `collegemaster`
--

CREATE TABLE `collegemaster` (
  `id` int(11) NOT NULL,
  `CollegeLogoImage` text NOT NULL,
  `CollegeName` varchar(50) NOT NULL,
  `EmailId` varchar(35) NOT NULL,
  `InstituteCode` varchar(50) NOT NULL,
  `PhoneNo` varchar(15) NOT NULL,
  `EstablishYear` varchar(50) NOT NULL,
  `Address` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `collegemaster`
--

INSERT INTO `collegemaster` (`id`, `CollegeLogoImage`, `CollegeName`, `EmailId`, `InstituteCode`, `PhoneNo`, `EstablishYear`, `Address`) VALUES
(1, 'college_1.png', 'Vidyapeeth Institute of Technology', 'info@vidyapeeth.edu', 'VIT123', '9373024121', '2010', 'Aalandi,Pune');

-- --------------------------------------------------------

--
-- Table structure for table `departmentmaster`
--

CREATE TABLE `departmentmaster` (
  `id` int(11) NOT NULL,
  `DepartmentName` varchar(50) NOT NULL,
  `DepartmentShortName` varchar(30) NOT NULL,
  `DepartmentLogoImage` text NOT NULL,
  `DepartmentCode` int(40) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `departmentmaster`
--

INSERT INTO `departmentmaster` (`id`, `DepartmentName`, `DepartmentShortName`, `DepartmentLogoImage`, `DepartmentCode`) VALUES
(1, 'Bachelor of Business Administration', 'BBA', 'abc.png', 121),
(2, 'Bachelor of Computer Application', 'BCA', 'abc.png', 122),
(3, 'Bachelor of Science in Microbiology', 'BSC-Microbiology', 'abc.png', 123),
(4, 'Bachelor of Science in Fashion Design', 'BSC-Fashion Design', 'abc.png', 124),
(6, 'abc.png', 'All', 'abc.png', 0),
(7, 'BSC', 'abc.jpg', 'abc.jpg', 113);

-- --------------------------------------------------------

--
-- Table structure for table `designationmaster`
--

CREATE TABLE `designationmaster` (
  `id` int(11) NOT NULL,
  `DesignationName` varchar(100) NOT NULL,
  `DesignationDescription` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `designationmaster`
--

INSERT INTO `designationmaster` (`id`, `DesignationName`, `DesignationDescription`) VALUES
(1, 'HOD', 'A Head of Department (HOD) is a managerial and academic leadership role responsible for overseeing a specific department, whether in a business, school, or university.'),
(2, 'Institute', 'An institute is an organization or building dedicated to a specific purpose, most commonly research or education.'),
(3, 'Faculties', 'An institute is an organization or building dedicated to a specific purpose, most commonly research or education.');

-- --------------------------------------------------------

--
-- Table structure for table `divisionmaster`
--

CREATE TABLE `divisionmaster` (
  `id` int(11) NOT NULL,
  `DivisionName` varchar(30) NOT NULL,
  `Description` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `divisionmaster`
--

INSERT INTO `divisionmaster` (`id`, `DivisionName`, `Description`) VALUES
(1, 'A', 'Excellent '),
(2, 'B', 'Best '),
(3, 'C', 'Average ');

-- --------------------------------------------------------

--
-- Table structure for table `examquestionpaper`
--

CREATE TABLE `examquestionpaper` (
  `id` int(11) NOT NULL,
  `DepartmentName` varchar(255) NOT NULL,
  `SemesterName` varchar(255) NOT NULL,
  `ExamType` varchar(255) NOT NULL,
  `Division` varchar(255) NOT NULL,
  `Subject` varchar(255) NOT NULL,
  `ExamDate` date NOT NULL,
  `ExamPaperTotalMark` int(11) NOT NULL,
  `TestPaperImage` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `examquestionpaper`
--

INSERT INTO `examquestionpaper` (`id`, `DepartmentName`, `SemesterName`, `ExamType`, `Division`, `Subject`, `ExamDate`, `ExamPaperTotalMark`, `TestPaperImage`) VALUES
(1, 'Bachelor of Business Administration', 'I', 'Internal', 'A', 'Principle of Management', '2025-10-28', 20, 'Principle of managment.png');

-- --------------------------------------------------------

--
-- Table structure for table `examtimetable`
--

CREATE TABLE `examtimetable` (
  `id` int(11) NOT NULL,
  `SelectDepartmentName` varchar(100) NOT NULL,
  `SelectSemesterName` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `examtimetable`
--

INSERT INTO `examtimetable` (`id`, `SelectDepartmentName`, `SelectSemesterName`) VALUES
(1, 'Bachelor of Business Administration', 'I'),
(2, 'Bachelor of Business Administration', 'II'),
(3, 'Bachelor of Business Administration', 'III');

-- --------------------------------------------------------

--
-- Table structure for table `examtypemaster`
--

CREATE TABLE `examtypemaster` (
  `Id` int(11) NOT NULL,
  `ExamType` varchar(30) NOT NULL,
  `Description` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `examtypemaster`
--

INSERT INTO `examtypemaster` (`Id`, `ExamType`, `Description`) VALUES
(1, 'Internal', 'Oral Exam,Viva'),
(2, 'Theory', 'Written Exam'),
(3, 'Practical', 'Practical Exam');

-- --------------------------------------------------------

--
-- Table structure for table `facultiesallotment`
--

CREATE TABLE `facultiesallotment` (
  `id` int(11) NOT NULL,
  `FirstName` varchar(100) NOT NULL,
  `MiddleName` varchar(100) DEFAULT NULL,
  `LastName` varchar(100) NOT NULL,
  `YearName` varchar(50) NOT NULL,
  `DivisionName` varchar(50) NOT NULL,
  `ExamType` varchar(50) NOT NULL,
  `SubjectName` varchar(150) NOT NULL,
  `ClassTeacher` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `facultiesallotment`
--

INSERT INTO `facultiesallotment` (`id`, `FirstName`, `MiddleName`, `LastName`, `YearName`, `DivisionName`, `ExamType`, `SubjectName`, `ClassTeacher`) VALUES
(1, 'Sagar', 'Ramesh', 'Shinde', '1st Year', 'A', 'Internal', 'Principle of Management', 'Yes'),
(2, 'Nikhil', 'Vijay', 'Pawar', '1st Year', 'A', 'Practical', 'Principle of Management', 'No'),
(3, 'Tejas', 'Arun', 'Jadhav', '1st Year', 'B', 'Theory', 'Principle of Management', 'Yes'),
(4, 'Neha', 'Suresh', 'Gawade', '2nd Year', 'A', 'Internal', 'Business communication', 'No'),
(5, 'Priyanka', 'Ramesh', 'Chavan', '2nd Year', 'B', 'Theory', 'Business communication', 'Yes');

-- --------------------------------------------------------

--
-- Table structure for table `fessstructure`
--

CREATE TABLE `fessstructure` (
  `id` int(11) NOT NULL,
  `Department` varchar(100) NOT NULL,
  `Year` varchar(20) NOT NULL,
  `HostelFees` decimal(10,2) DEFAULT 0.00,
  `TravelFees` decimal(10,2) DEFAULT 0.00,
  `CourseFees` decimal(10,2) DEFAULT 0.00,
  `DevelopmentFees` decimal(10,2) DEFAULT 0.00,
  `TotalFees` decimal(10,2) GENERATED ALWAYS AS (`HostelFees` + `TravelFees` + `CourseFees` + `DevelopmentFees`) STORED
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fessstructure`
--

INSERT INTO `fessstructure` (`id`, `Department`, `Year`, `HostelFees`, `TravelFees`, `CourseFees`, `DevelopmentFees`) VALUES
(1, 'Bachelor of Business Administration', '1st Year', 10000.00, 12000.00, 7000.00, 5000.00),
(2, 'Bachelor of Business Administration', '2nd Year', 10000.00, 12000.00, 6000.00, 4000.00),
(3, 'Bachelor of Business Administration', '3rd Year', 10000.00, 12000.00, 5000.00, 2000.00),
(4, 'Bachelor of Computer Application', '1st Year', 10000.00, 12000.00, 10000.00, 8000.00),
(5, 'Bachelor of Computer Application', '2nd Year', 10000.00, 12000.00, 9000.00, 7000.00),
(6, 'Bachelor of Computer Application', '3rd Year', 10000.00, 12000.00, 7500.00, 5500.00),
(7, 'Bachelor of Science in Microbiology', '1st Year', 10000.00, 12000.00, 9000.00, 7000.00),
(8, 'Bachelor of Science in Microbiology', '2nd Year', 10000.00, 12000.00, 8000.00, 5000.00),
(9, 'Bachelor of Science in Microbiology', '3rd Year', 10000.00, 12000.00, 8000.00, 4000.00),
(10, 'Bachelor of Science in Fashion Design', '1st Year', 10000.00, 12000.00, 10000.00, 8000.00),
(11, 'Bachelor of Science in Fashion Design', '2nd Year', 10000.00, 12000.00, 8554.00, 6026.00),
(12, 'Bachelor of Science in Fashion Design', '3rd Year', 10000.00, 12000.00, 6550.00, 5000.00);

-- --------------------------------------------------------

--
-- Table structure for table `inquiries`
--

CREATE TABLE `inquiries` (
  `id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `message` text NOT NULL,
  `status` varchar(20) DEFAULT 'Pending',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `inquiries`
--

INSERT INTO `inquiries` (`id`, `student_id`, `title`, `message`, `status`, `created_at`) VALUES
(1, 0, 'water', 'drinking water problem ', 'Solved', '2025-12-19 10:01:59'),
(2, 0, 'bench', 'old benchs', 'Pending', '2025-12-19 10:45:27'),
(3, 0, 'faculty', 'science faculty', 'Solved', '2025-12-19 10:58:31'),
(4, 1, 'ok', 'ok', 'Pending', '2025-12-19 11:04:36'),
(5, 1, 'Cs department', 'Computer issues', 'Solved', '2025-12-19 14:12:16'),
(6, 1, 'CS department', 'Wifi connections', 'Solved', '2025-12-19 14:14:26'),
(7, 1, 'Water', 'Drinking water problem', 'Pending', '2025-12-19 15:36:47');

-- --------------------------------------------------------

--
-- Table structure for table `inquiry`
--

CREATE TABLE `inquiry` (
  `id` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `subject` varchar(100) DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `message` text DEFAULT NULL,
  `created_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `inquiry`
--

INSERT INTO `inquiry` (`id`, `name`, `email`, `subject`, `phone`, `message`, `created_at`) VALUES
(1, 'Pradnya', 'duaisdh@gmail.con', 'Exam', '985435678', 'ajsfdgehbznhsgkdr setkzhbhdfgjn', '2025-10-31 14:51:00');

-- --------------------------------------------------------

--
-- Table structure for table `semestermaster`
--

CREATE TABLE `semestermaster` (
  `id` int(11) NOT NULL,
  `SemesterName` varchar(30) NOT NULL,
  `Description` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `semestermaster`
--

INSERT INTO `semestermaster` (`id`, `SemesterName`, `Description`) VALUES
(1, 'I', 'First Semester'),
(2, 'II', 'Second Semester'),
(3, 'III', 'Third Semester'),
(4, 'IV', 'Forth Semester'),
(5, 'V', 'Fifth Semester'),
(6, 'VI', 'Sixth Semester');

-- --------------------------------------------------------

--
-- Table structure for table `studentadd`
--

CREATE TABLE `studentadd` (
  `id` int(11) NOT NULL,
  `FirstName` varchar(50) NOT NULL,
  `MiddleName` varchar(50) DEFAULT NULL,
  `LastName` varchar(50) NOT NULL,
  `Gender` varchar(10) NOT NULL,
  `DateOfBirth` date NOT NULL,
  `SelectDepartmentName` varchar(100) NOT NULL,
  `SelectYear` varchar(20) NOT NULL,
  `SelectDivision` varchar(10) NOT NULL,
  `RolINo` varchar(20) NOT NULL,
  `Street` varchar(100) NOT NULL,
  `City` varchar(50) NOT NULL,
  `Pin Code` varchar(10) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `Photo` varchar(255) DEFAULT NULL,
  `QRPhoto` varchar(255) DEFAULT NULL,
  `Password` varchar(255) DEFAULT NULL,
  `Email` varchar(100) DEFAULT NULL,
  `ParentAadharNo` varchar(12) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `studentadd`
--

INSERT INTO `studentadd` (`id`, `FirstName`, `MiddleName`, `LastName`, `Gender`, `DateOfBirth`, `SelectDepartmentName`, `SelectYear`, `SelectDivision`, `RolINo`, `Street`, `City`, `Pin Code`, `created_at`, `Photo`, `QRPhoto`, `Password`, `Email`, `ParentAadharNo`) VALUES
(1, 'Pradnya', 'Shivaji', 'Sawant', 'Female', '2004-06-26', 'Bachelor of Business Administration', '1st Year', '1', '101', 'masuchiwadi', 'sangli', '415413', '2025-10-29 07:34:37', 'photo.png', 'qr.png', '2004', 'Pradnya@gmail.com', '371366124521'),
(2, 'Arpita', 'Ashok', 'Jagtap', 'Female', '2004-12-21', 'Bachelor of Business Administration', '1st Year', '2', '1101', 'Yevlewadi', 'sangli', '415404', '2025-10-29 07:39:23', 'student_2.png', NULL, '123456', NULL, '123456789012'),
(3, 'Hrshani', 'Nivas', 'Dubal', 'Female', '2003-04-20', 'Bachelor of Computer Application', '2nd Year', '2', '201', 'Yevlewadi', 'sangli', '415111', '2025-10-30 15:44:16', 'people (1).png', NULL, 'HARSHANI2003', 'dubalharshani188@gmail.com', '371366124521'),
(4, 'Hrshani', 'Nivas', 'Dubal', 'Female', '2003-04-20', 'Bachelor of Computer Application', '2nd Year', '2', '201', 'Yevlewadi', 'sangli', '415111', '2025-10-30 15:45:49', 'people (1).png', NULL, 'HARSHANI2003', 'dubalharshani9@gmail.com', '371366124521'),
(5, 'mahi', 'vijay', 'shinde', 'Female', '2002-02-11', 'Bachelor of Business Administration', '1st Year', '1', '102', 'masuchiwadi', 'karad', '415111', '2025-11-01 08:34:09', 'woman (1).png', 'qr.png', '432156', 'dipachavan2210@gmail.com', '123456789014'),
(6, 'Sachin ', 'Tatoba', 'Thorat', 'Male', '2003-07-17', 'Bachelor of Computer Application', '1st Year', '1', '202', 'karad', 'Satara', '415110', '2025-11-05 17:15:47', 'boy.png', 'qr_code (6).png', 'Sachin@17', 'thoratsachin374@gmail.com', '665544332211'),
(7, 'Drshan', 'Sanjay', 'Garud', 'Male', '2004-04-24', 'Bachelor of Science in Fashion Design', '1st Year', '1', '301', 'karad', 'Satara', '415110', '2025-11-05 17:19:19', 'man.png', 'qr_code.png', 'Dashan@87', 'garuddarshan24@gmail.com', '998877665544');

-- --------------------------------------------------------

--
-- Table structure for table `studentlectureattendance`
--

CREATE TABLE `studentlectureattendance` (
  `id` int(11) NOT NULL,
  `StudentName` varchar(255) NOT NULL,
  `Department` varchar(255) NOT NULL,
  `Year` varchar(50) NOT NULL,
  `Semester` varchar(50) NOT NULL,
  `Division` varchar(50) NOT NULL,
  `Subject` varchar(255) NOT NULL,
  `AttendanceDate` date NOT NULL,
  `AbsentRollNo` varchar(255) DEFAULT NULL,
  `CreatedAt` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_general_ci;

--
-- Dumping data for table `studentlectureattendance`
--

INSERT INTO `studentlectureattendance` (`id`, `StudentName`, `Department`, `Year`, `Semester`, `Division`, `Subject`, `AttendanceDate`, `AbsentRollNo`, `CreatedAt`) VALUES
(1, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Principle of Management', '2025-10-28', '', '2025-10-29 08:21:26'),
(2, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Principle of Management', '2025-10-29', '101', '2025-10-29 08:22:20'),
(3, 'Arpita Ashok Jagtap', 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Advanced Pattern Making', '2025-11-05', '', '2025-11-05 17:26:08'),
(4, 'Sachin  Tatoba Thorat', 'Bachelor of Computer Application', '1st Year', 'I', 'A', 'Computer Application in Business', '2025-11-05', '202', '2025-11-05 17:26:50');

-- --------------------------------------------------------

--
-- Table structure for table `studentmarks`
--

CREATE TABLE `studentmarks` (
  `id` int(11) NOT NULL,
  `StudentName` varchar(255) NOT NULL,
  `Department` varchar(255) NOT NULL,
  `Year` varchar(50) NOT NULL,
  `Semester` varchar(50) NOT NULL,
  `Division` varchar(50) NOT NULL,
  `RollNo` varchar(50) NOT NULL,
  `Subject` varchar(255) NOT NULL,
  `ObtainMarks` int(11) NOT NULL,
  `CreatedAt` timestamp NOT NULL DEFAULT current_timestamp(),
  `TotalMarks` int(11) DEFAULT 100,
  `Status` varchar(10) DEFAULT 'Pass'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `studentmarks`
--

INSERT INTO `studentmarks` (`id`, `StudentName`, `Department`, `Year`, `Semester`, `Division`, `RollNo`, `Subject`, `ObtainMarks`, `CreatedAt`, `TotalMarks`, `Status`) VALUES
(1, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', '101', 'Principle of Management', 38, '2025-10-29 08:16:30', 100, 'Pass'),
(2, 'Arpita Ashok Jagtap', 'Bachelor of Computer Application', '1st Year', 'II', 'A', '201', 'Cloud Computing', 50, '2025-11-05 17:00:33', 100, 'Pass'),
(3, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', '101', 'Business communication', 55, '2025-11-05 17:31:21', 100, 'Pass'),
(4, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', '101', 'Computer Networks', 34, '2025-11-05 17:35:38', 100, 'Fail'),
(5, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', '101', 'Business Environment ', 40, '2025-11-05 17:36:49', 92, 'Pass');

-- --------------------------------------------------------

--
-- Table structure for table `studentpracticalattendance`
--

CREATE TABLE `studentpracticalattendance` (
  `id` int(11) NOT NULL,
  `StudentName` varchar(150) NOT NULL,
  `Department` varchar(100) NOT NULL,
  `Year` varchar(50) NOT NULL,
  `Semester` varchar(50) NOT NULL,
  `Division` varchar(20) NOT NULL,
  `Subject` varchar(100) NOT NULL,
  `AttendanceDate` date NOT NULL,
  `AbsentRollNo` varchar(255) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `studentpracticalattendance`
--

INSERT INTO `studentpracticalattendance` (`id`, `StudentName`, `Department`, `Year`, `Semester`, `Division`, `Subject`, `AttendanceDate`, `AbsentRollNo`, `created_at`) VALUES
(1, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Principle of Management', '2025-10-28', '', '2025-10-29 08:27:20'),
(2, 'Pradnya Shivaji Sawant', 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Principle of Management', '2025-10-28', '101', '2025-10-29 08:27:43'),
(3, 'Sachin  Tatoba Thorat', 'Bachelor of Computer Application', '1st Year', 'I', 'A', 'Computer Fundamentals', '2025-11-05', '', '2025-11-05 17:27:43'),
(4, 'Arpita Ashok Jagtap', 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Business Low', '2025-11-05', '', '2025-11-05 17:28:38');

-- --------------------------------------------------------

--
-- Table structure for table `subjectmaster`
--

CREATE TABLE `subjectmaster` (
  `id` int(11) NOT NULL,
  `DepartmentName` varchar(100) NOT NULL,
  `YearName` varchar(20) NOT NULL,
  `SemesterName` varchar(20) NOT NULL,
  `ExamType` varchar(50) NOT NULL,
  `DivisionName` varchar(10) NOT NULL,
  `SubjectName` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `subjectmaster`
--

INSERT INTO `subjectmaster` (`id`, `DepartmentName`, `YearName`, `SemesterName`, `ExamType`, `DivisionName`, `SubjectName`) VALUES
(1, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'A', 'Principle of Management'),
(2, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'A', 'Principle of Management'),
(3, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'A', 'Principle of Management'),
(4, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'B', 'Principle of Management'),
(5, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'B', 'Principle of Management'),
(6, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'B', 'Principle of Management'),
(7, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'C', 'Principle of Management'),
(8, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'C', 'Principle of Management'),
(9, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'C', 'Principle of Management'),
(10, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'A', 'Finance Acountancy'),
(11, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'A', 'Finance Acountancy'),
(12, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'A', 'Finance Acountancy'),
(13, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'B', 'Finance Acountancy'),
(14, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'B', 'Finance Acountancy'),
(15, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'B', 'Finance Acountancy'),
(16, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'C', 'Finance Acountancy'),
(17, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'C', 'Finance Acountancy'),
(18, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'C', 'Finance Acountancy'),
(19, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'A', 'Business communication'),
(20, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'A', 'Business communication'),
(21, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'A', 'Business communication'),
(22, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'B', 'Business communication'),
(23, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'B', 'Business communication'),
(24, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'B', 'Business communication'),
(25, 'Bachelor of Business Administration', '1st Year', 'I', 'Internal', 'C', 'Business communication'),
(26, 'Bachelor of Business Administration', '1st Year', 'I', 'Theory', 'C', 'Business communication'),
(27, 'Bachelor of Business Administration', '1st Year', 'I', 'Practical', 'C', 'Business communication'),
(28, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'A', 'Computer Application in Business  '),
(29, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'A', 'Computer Application in Business  '),
(30, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'A', 'Computer Application in Business  '),
(31, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'B', 'Computer Application in Business  '),
(32, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'B', 'Computer Application in Business  '),
(33, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'B', 'Computer Application in Business  '),
(34, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'C', 'Computer Application in Business  '),
(35, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'C', 'Computer Application in Business  '),
(36, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'C', 'Computer Application in Business  '),
(37, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'A', 'Business Maths'),
(38, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'A', 'Business Maths'),
(39, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'A', 'Business Maths'),
(40, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'B', 'Business Maths'),
(41, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'A', 'Business Maths'),
(42, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'A', 'Business Maths'),
(43, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'B', 'Business Maths'),
(44, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'B', 'Business Maths'),
(45, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'C', 'Business Maths'),
(46, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'C', 'Business Maths'),
(47, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'C', 'Business Maths'),
(48, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'A', 'Micro-Economics'),
(49, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'A', 'Micro-Economics'),
(50, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'A', 'Micro-Economics'),
(51, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'B', 'Micro-Economics'),
(52, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'B', 'Micro-Economics'),
(53, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'B', 'Micro-Economics'),
(54, 'Bachelor of Business Administration', '1st Year', 'II', 'Internal', 'C', 'Micro-Economics'),
(55, 'Bachelor of Business Administration', '1st Year', 'II', 'Theory', 'C', 'Micro-Economics'),
(56, 'Bachelor of Business Administration', '1st Year', 'II', 'Practical', 'C', 'Micro-Economics'),
(57, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'A', 'Marketing Management'),
(58, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'A', 'Marketing Management'),
(59, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'A', 'Marketing Management'),
(60, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'B', 'Marketing Management'),
(61, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'B', 'Marketing Management'),
(62, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'B', 'Marketing Management'),
(63, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'C', 'Marketing Management'),
(64, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'C', 'Marketing Management'),
(65, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'C', 'Marketing Management'),
(66, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'A', 'Organization Behavior '),
(67, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'A', 'Organization Behavior '),
(68, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'A', 'Organization Behavior '),
(69, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'B', 'Organization Behavior '),
(70, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'B', 'Organization Behavior '),
(71, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'B', 'Organization Behavior '),
(72, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'C', 'Organization Behavior '),
(73, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'C', 'Organization Behavior '),
(74, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'C', 'Organization Behavior '),
(75, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'A', 'Quotative Technics '),
(76, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'A', 'Quotative Technics '),
(77, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'A', 'Quotative Technics '),
(78, 'Bachelor of Business Administration', '2nd Year', 'III', 'Practical', 'B', 'Quotative Technics '),
(79, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'B', 'Quotative Technics '),
(80, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'B', 'Quotative Technics '),
(81, 'Bachelor of Business Administration', '2nd Year', 'III', 'Internal', 'C', 'Quotative Technics '),
(82, 'Bachelor of Business Administration', '2nd Year', 'III', 'Theory', 'C', 'Quotative Technics '),
(83, 'Bachelor of Business Administration', '2nd Year', 'IV', 'Internal', 'A', 'Cost Accountance '),
(84, 'Bachelor of Business Administration', '2nd Year', 'IV', 'Theory', 'A', 'Cost Accountance '),
(85, 'Bachelor of Business Administration', '2nd Year', 'IV', 'Practical', 'A', 'Cost Accountance ');

-- --------------------------------------------------------

--
-- Table structure for table `syllabusmaster`
--

CREATE TABLE `syllabusmaster` (
  `id` int(11) NOT NULL,
  `DepartmentName` varchar(100) DEFAULT NULL,
  `YearName` varchar(100) DEFAULT NULL,
  `SemesterName` varchar(100) DEFAULT NULL,
  `DivisionName` varchar(100) DEFAULT NULL,
  `SubjectName` varchar(100) DEFAULT NULL,
  `SyllabusImage` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `syllabusmaster`
--

INSERT INTO `syllabusmaster` (`id`, `DepartmentName`, `YearName`, `SemesterName`, `DivisionName`, `SubjectName`, `SyllabusImage`) VALUES
(1, 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Principle of Management', 'LINUX PRACTICAL ASSINGMENT 1.docx'),
(2, 'Bachelor of Business Administration', '1st Year', 'I', 'A', 'Business communication', 'vp.pdf');

-- --------------------------------------------------------

--
-- Table structure for table `yearmaster`
--

CREATE TABLE `yearmaster` (
  `id` int(11) NOT NULL,
  `YearName` varchar(30) NOT NULL,
  `Description` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `yearmaster`
--

INSERT INTO `yearmaster` (`id`, `YearName`, `Description`) VALUES
(1, '1st Year', 'A \"1st year\" generally refers to the first year of a course, like high school or university, where s'),
(2, '2nd Year', 'A \"2nd year\" description generally refers to a student in their second year of a program or an emplo'),
(3, '3rd Year', 'A \"3rd year\" description depends on the context, but it generally refers to the third year of a prog'),
(4, 'IV', '4th Year');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `addfaculties`
--
ALTER TABLE `addfaculties`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `Email` (`Email`);

--
-- Indexes for table `addsubject`
--
ALTER TABLE `addsubject`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `assignmentmaster`
--
ALTER TABLE `assignmentmaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `carousel`
--
ALTER TABLE `carousel`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `collegemaster`
--
ALTER TABLE `collegemaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `departmentmaster`
--
ALTER TABLE `departmentmaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `designationmaster`
--
ALTER TABLE `designationmaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `divisionmaster`
--
ALTER TABLE `divisionmaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `examquestionpaper`
--
ALTER TABLE `examquestionpaper`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `examtimetable`
--
ALTER TABLE `examtimetable`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `examtypemaster`
--
ALTER TABLE `examtypemaster`
  ADD PRIMARY KEY (`Id`);

--
-- Indexes for table `facultiesallotment`
--
ALTER TABLE `facultiesallotment`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `fessstructure`
--
ALTER TABLE `fessstructure`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `inquiries`
--
ALTER TABLE `inquiries`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `inquiry`
--
ALTER TABLE `inquiry`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `semestermaster`
--
ALTER TABLE `semestermaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `studentadd`
--
ALTER TABLE `studentadd`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `studentlectureattendance`
--
ALTER TABLE `studentlectureattendance`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `studentmarks`
--
ALTER TABLE `studentmarks`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `studentpracticalattendance`
--
ALTER TABLE `studentpracticalattendance`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `subjectmaster`
--
ALTER TABLE `subjectmaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `syllabusmaster`
--
ALTER TABLE `syllabusmaster`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `yearmaster`
--
ALTER TABLE `yearmaster`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `addfaculties`
--
ALTER TABLE `addfaculties`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=30;

--
-- AUTO_INCREMENT for table `addsubject`
--
ALTER TABLE `addsubject`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=73;

--
-- AUTO_INCREMENT for table `assignmentmaster`
--
ALTER TABLE `assignmentmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `carousel`
--
ALTER TABLE `carousel`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `collegemaster`
--
ALTER TABLE `collegemaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `departmentmaster`
--
ALTER TABLE `departmentmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `designationmaster`
--
ALTER TABLE `designationmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `divisionmaster`
--
ALTER TABLE `divisionmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `examquestionpaper`
--
ALTER TABLE `examquestionpaper`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `examtimetable`
--
ALTER TABLE `examtimetable`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `examtypemaster`
--
ALTER TABLE `examtypemaster`
  MODIFY `Id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `facultiesallotment`
--
ALTER TABLE `facultiesallotment`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `fessstructure`
--
ALTER TABLE `fessstructure`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `inquiries`
--
ALTER TABLE `inquiries`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `inquiry`
--
ALTER TABLE `inquiry`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `semestermaster`
--
ALTER TABLE `semestermaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `studentadd`
--
ALTER TABLE `studentadd`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `studentlectureattendance`
--
ALTER TABLE `studentlectureattendance`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `studentmarks`
--
ALTER TABLE `studentmarks`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `studentpracticalattendance`
--
ALTER TABLE `studentpracticalattendance`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `subjectmaster`
--
ALTER TABLE `subjectmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=86;

--
-- AUTO_INCREMENT for table `syllabusmaster`
--
ALTER TABLE `syllabusmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `yearmaster`
--
ALTER TABLE `yearmaster`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
