-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3307
-- Generation Time: Dec 15, 2025 at 09:49 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `catering_system`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `admin_id` int(11) NOT NULL,
  `username` varchar(255) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`admin_id`, `username`, `password`, `created_at`) VALUES
(8, 'ivan', '$2b$12$0XJOcDepLbUbotAqg2NXEOczrgI0RY00M9lOm3/iT.XqmzXwzasD.', '2025-12-01 13:29:36'),
(9, 'Hilarry', '$2b$12$fTezSiEBGvEmMN4qoefkr.kIiLMG.fyoA2g6g5ra78NEWuTdYEN0.', '2025-12-02 00:05:47'),
(10, 'admin', '$2b$12$t/yPS9Bf5XTx2nr2wOJjIOfSp4O9QGkda6FgEa4qDzqxa2DBjg8S2', '2025-12-05 02:01:53'),
(11, 'beni', '$2b$12$EKBQSKTm9JYNUO450ZD9lOX4iAHc868nsr6xRLTG5V/Z9QR0Khw.W', '2025-12-06 05:41:21');

-- --------------------------------------------------------

--
-- Table structure for table `customers`
--

CREATE TABLE `customers` (
  `customer_id` int(11) NOT NULL,
  `name` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `customers`
--

INSERT INTO `customers` (`customer_id`, `name`) VALUES
(1, 'ivan'),
(2, 'Hilarry'),
(3, '123'),
(4, 'ivan2'),
(5, '1234'),
(6, 'ivan'),
(7, 'ivan2'),
(8, '789'),
(9, '097'),
(10, 'ivan45'),
(11, 'ivasfd'),
(12, 'ivan'),
(13, 'ivan1213'),
(14, '23w5'),
(15, '9297334643'),
(16, '2313'),
(17, '0000'),
(18, 'fgsddfsfsa'),
(19, '2234'),
(20, 'r4wdsf'),
(21, 'wwwwwwww'),
(22, 'hilarry'),
(23, 'Hilarry'),
(24, 'ruzzel'),
(25, 'ivan'),
(26, '12345678'),
(27, '1223434'),
(28, 'ivan'),
(29, 'ivan'),
(30, 'ivan'),
(31, '1234567'),
(32, 'ivan'),
(33, 'ivan135'),
(34, 'Hilarry Angulo'),
(35, 'ivan'),
(36, 'ruzzel'),
(37, 'ruzzel'),
(38, 'ivan'),
(39, '13354res'),
(40, 'ivan'),
(41, '827823'),
(42, '84389-497379'),
(43, 'ivan1234567'),
(44, 'Test Customer'),
(45, '1'),
(46, 'ivan4'),
(47, '09'),
(48, '12'),
(49, 'iqg'),
(50, '12'),
(51, '123'),
(52, 'ivanb'),
(53, 'srr'),
(54, 'lee'),
(55, 'as'),
(56, '921w3727'),
(57, '1233223223'),
(58, 'udfhsdhf'),
(59, '1'),
(60, '12344555'),
(61, 'deli'),
(62, '088'),
(63, 'fxfgdfhf'),
(64, 'hilarry'),
(65, '1234567'),
(66, 'ivan'),
(67, 'beh'),
(68, 'bb'),
(69, 'bibi'),
(70, 'all'),
(71, '1'),
(72, '23'),
(73, 'ivan'),
(74, 'ivan'),
(75, '1234'),
(76, 'ivan'),
(77, 'ivan'),
(78, 'ivan'),
(79, 'ivan '),
(80, 'ivan'),
(81, 'ivan1305'),
(82, 'hilarry'),
(83, 'ivan'),
(84, 'ivan'),
(85, 'hbj'),
(86, '6'),
(87, 'ivan'),
(88, '90'),
(89, 'ivan'),
(90, 'vgdthf'),
(91, '1'),
(92, 'ivan'),
(93, 'ivan'),
(94, 'iugv'),
(95, 'vbh90'),
(96, 'ivan'),
(97, 'ivan');

-- --------------------------------------------------------

--
-- Table structure for table `deliveries`
--

CREATE TABLE `deliveries` (
  `delivery_id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `status` varchar(50) DEFAULT 'pending',
  `delivery_date` date DEFAULT NULL,
  `delivery_address` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `deliveries`
--

INSERT INTO `deliveries` (`delivery_id`, `order_id`, `status`, `delivery_date`, `delivery_address`) VALUES
(16, 38, 'pending', '2025-12-02', 'tuy'),
(17, 39, 'in transit', '2025-12-02', NULL),
(18, 40, 'pending', '2025-12-29', 'wdsadsad'),
(19, 41, 'in transit', '2025-12-03', 'brgy palincaro'),
(20, 42, 'canceled', '2025-12-09', '31w'),
(21, 43, 'delivered', '2025-12-03', 'ojoh'),
(22, 44, 'pending', '2026-01-01', '121323e23'),
(23, 45, 'pending', '2025-12-05', 'ivansaza'),
(24, 46, 'delivered', '2025-12-05', 'TUY BATANGAS'),
(25, 47, 'pending', '2025-12-05', 'Palincaro'),
(26, 48, 'delivered', '2025-12-09', 'TUY'),
(27, 49, 'pending', '2025-12-05', '1w'),
(28, 50, 'in transit', '2026-01-03', '1232ewqewqewqeq'),
(29, 50, 'pending', '2025-12-31', 'tuy'),
(30, 50, 'pending', '2025-12-31', 'TUY'),
(31, 50, 'pending', '2025-12-31', 'ass'),
(32, 50, 'pending', '2025-12-31', NULL),
(33, 51, 'pending', '2025-12-06', 'adsadsadsaffsa'),
(34, 52, 'pending', '2025-12-06', 'kbbbbbbbbbbbbbbbbb'),
(35, 53, 'pending', '2025-12-06', 't7t7yuiui'),
(36, 54, 'delivered', '2025-12-12', 'Obispo'),
(37, 56, 'pending', '2025-12-13', 'adsadsa'),
(38, 57, 'pending', '2026-01-12', NULL),
(39, 61, 'in transit', '2025-12-17', '2ewqew'),
(40, 66, 'pending', '2025-12-15', 'Tuy'),
(41, 67, 'pending', '2025-12-15', 'TUY'),
(42, 68, 'pending', '2025-12-17', NULL),
(43, 71, 'pending', '2025-12-15', 'tuy'),
(44, 65, 'in transit', '2025-12-19', NULL),
(45, 73, 'delivered', '2025-12-15', 'fyufyugyhj'),
(46, 76, 'delivered', '2025-12-15', 'tuy'),
(47, 77, 'pending', '2025-12-15', 'putol'),
(48, 78, 'pending', '2025-12-15', 'Tuy');

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

CREATE TABLE `feedback` (
  `feedback_id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `rating` int(11) DEFAULT NULL CHECK (`rating` >= 1 and `rating` <= 5),
  `comments` text DEFAULT NULL,
  `submitted_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `feedback`
--

INSERT INTO `feedback` (`feedback_id`, `order_id`, `rating`, `comments`, `submitted_at`) VALUES
(9, 43, 5, 'very good!', '2025-12-04 05:35:31'),
(10, 42, 1, 'not good', '2025-12-04 05:38:22'),
(11, 47, 5, 'Benidick', '2025-12-05 02:03:28'),
(12, 46, 5, '', '2025-12-14 11:39:08'),
(13, 38, 5, '', '2025-12-14 11:39:23'),
(14, 39, 5, '', '2025-12-14 11:39:30'),
(15, 40, 5, '', '2025-12-14 11:39:37'),
(16, 41, 5, '', '2025-12-14 11:39:43'),
(17, 59, 5, '', '2025-12-14 11:39:52');

-- --------------------------------------------------------

--
-- Table structure for table `menu`
--

CREATE TABLE `menu` (
  `menu_id` int(11) NOT NULL,
  `dish_name` varchar(255) DEFAULT NULL,
  `price` float DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `stock_quantity` int(11) DEFAULT 200,
  `description` text DEFAULT '',
  `ingredients` text DEFAULT '',
  `serving_size` varchar(255) DEFAULT '',
  `prep_method` varchar(255) DEFAULT '',
  `spice_level` varchar(50) DEFAULT 'Mild',
  `diet_type` varchar(100) DEFAULT 'Standard',
  `material` varchar(255) DEFAULT '',
  `dimensions` varchar(255) DEFAULT '',
  `capacity` varchar(255) DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `menu`
--

INSERT INTO `menu` (`menu_id`, `dish_name`, `price`, `category`, `stock_quantity`, `description`, `ingredients`, `serving_size`, `prep_method`, `spice_level`, `diet_type`, `material`, `dimensions`, `capacity`) VALUES
(4293, 'Buffalo Cauliflower Wings', 150, 'Appetizers', 186, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4294, 'Steamed Dumplings', 120, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4295, 'Quesadillas', 100, 'Appetizers', 199, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4296, 'Classic Cheese Board', 80, 'Appetizers', 199, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4297, 'Ultimate Loaded Nachos', 70, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4298, 'Mozzarella Sticks', 90, 'Appetizers', 205, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4299, 'Mini Quiches', 110, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4300, 'Stuffed Mushrooms', 130, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4301, 'Shrimp Cocktail', 140, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4302, 'Bruschetta', 95, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4303, 'Spinach Artichoke Dip', 105, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4304, 'Chicken Satay', 125, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4305, 'Deviled Eggs', 85, 'Appetizers', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4306, 'Chicken Alfredo Pasta', 180, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4307, 'Chicken Parm Pasta', 190, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4308, 'Chicken Florentina Pasta', 200, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4309, 'Beef Bulalo', 250, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4310, 'Lasagna al Forno', 220, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4311, 'Tokwa\'t Baboy', 150, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4312, 'Sushi Bake', 180, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4313, 'Sinigang na Hipon', 250, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4314, 'Caesar Salad Roast Chicken', 210, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4315, 'Cordon Bleu', 230, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4316, 'Grilled Salmon', 260, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4317, 'Beef Stew', 240, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4318, 'Pasta Primavera', 190, 'Main Courses', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4319, 'Honey Mustard Potatoes', 90, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4320, 'Garlic Butter Rice', 60, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4321, 'Herb Butter Rice', 60, 'Side Dishes', 199, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4322, 'Bacon Fried Rice', 80, 'Side Dishes', 199, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4323, 'Kimchi Fried Rice', 90, 'Side Dishes', 199, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4324, 'Chicken Teriyaki Fried Rice', 100, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4325, 'Shrimp Fried Rice', 120, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4326, 'Garlic Fried Rice', 70, 'Side Dishes', 201, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4327, 'Chicken Fried Rice', 100, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4328, 'Roasted Baby Potatoes', 110, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4329, 'Mashed Potatoes', 85, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4330, 'Coleslaw', 75, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4331, 'Garlic Bread', 65, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4332, 'Roasted Vegetables', 95, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4333, 'Corn on the Cob', 80, 'Side Dishes', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4334, 'Strawberry Shortcake Biscuits', 80, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4335, 'Tiramisu', 120, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4336, 'Meringue', 70, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4337, 'Mini Cheesecake', 90, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4338, 'Halo-Halo', 60, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4339, 'Lechen Flan', 80, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4340, 'Karioka', 50, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4341, 'Turon', 40, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4342, 'Banana Cue', 30, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4343, 'Buchi', 50, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4344, 'Taho', 40, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4345, 'Chocolate Cake', 100, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4346, 'Ice Cream Sundae', 110, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4347, 'Fruit Tart', 85, 'Desserts', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4348, 'Apple Juice', 40, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4349, 'Cucumber Juice', 40, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4350, 'Strawberry Juice', 50, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4351, 'Iced Tea', 30, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4352, 'Sprite', 25, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4353, 'Royal', 30, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4354, 'Coca-cola', 30, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4355, 'Mountain Dew', 35, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4356, 'Lemonade', 45, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4357, 'Iced Coffee', 50, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4358, 'Smoothie', 55, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4359, 'Wine', 120, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4360, 'Beer', 60, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4361, 'Martini', 100, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4362, 'Water', 20, 'Drinks', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4363, 'Tables', 100, 'Furniture', 193, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4364, 'Chairs', 20, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4365, 'Buffet/food station', 200, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4366, 'Beverage station', 150, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4367, 'Serving cart', 80, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4368, 'Bar counter', 250, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4369, 'Stage', 300, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4370, 'Backdrop', 50, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4371, 'Tent', 400, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4372, 'cloth/linens', 30, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4373, 'Trash bin', 10, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4375, 'Partition', 90, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4376, 'Sofa', 350, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4377, 'Bench', 70, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4378, 'Lighting stand', 110, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4379, 'Cooler', 60, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4380, 'Warmer', 140, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4382, 'Coat rack', 45, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4383, 'Chafing Dish Set', 50, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4384, 'Tiffany Chair', 40, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4385, 'Cocktail Table', 110, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4386, 'Chocolate Fountain', 150, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4387, 'Red Carpet', 100, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4388, 'Projector & Screen', 300, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4389, 'Sound System', 350, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4390, 'Flower Vase', 25, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4391, 'Chafing Dish Set', 50, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4392, 'Tiffany Chair', 40, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4393, 'Cocktail Table', 110, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4394, 'Chocolate Fountain', 150, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4395, 'Red Carpet', 100, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4396, 'Projector & Screen', 300, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4397, 'Sound System', 350, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', ''),
(4398, 'Flower Vase', 25, 'Furniture', 200, '', '', '', '', 'Mild', 'Standard', '', '', '');

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `order_id` int(11) NOT NULL,
  `customer_id` int(11) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `total_amount` float DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `schedule` date DEFAULT NULL,
  `event_theme` varchar(255) DEFAULT NULL,
  `venue` varchar(255) DEFAULT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`order_id`, `customer_id`, `status`, `total_amount`, `created_at`, `schedule`, `event_theme`, `venue`, `notes`) VALUES
(20, 28, 'pending', 0, '2025-11-29 11:31:09', '2025-12-01', NULL, NULL, NULL),
(21, 29, 'pending', 0, '2025-11-29 11:40:44', '2025-11-29', NULL, NULL, NULL),
(34, 1, 'pending', 0, '2025-12-01 14:12:59', '2024-12-15', NULL, NULL, NULL),
(35, 44, 'pending', 0, '2025-12-01 14:13:18', '2024-12-20', NULL, NULL, NULL),
(38, 47, 'pending', 0, '2025-12-01 16:35:26', '2025-12-02', NULL, NULL, NULL),
(39, 48, 'pending', 0, '2025-12-01 16:36:02', '2025-12-08', NULL, NULL, NULL),
(40, 49, 'pending', 0, '2025-12-02 05:28:56', '2025-12-29', NULL, NULL, NULL),
(41, 50, 'pending', 0, '2025-12-03 12:26:21', '2025-12-03', NULL, NULL, NULL),
(42, 51, 'pending', 0, '2025-12-03 14:22:25', '2025-12-26', NULL, NULL, NULL),
(43, 53, 'pending', 0, '2025-12-03 15:08:40', '2025-12-03', NULL, NULL, NULL),
(44, 54, 'pending', 0, '2025-12-04 05:34:10', '2026-01-01', NULL, NULL, NULL),
(45, 55, 'pending', 0, '2025-12-04 16:48:31', '2025-12-05', NULL, NULL, NULL),
(46, 56, 'pending', 0, '2025-12-05 01:54:27', '2025-12-05', NULL, NULL, NULL),
(47, 57, 'pending', 0, '2025-12-05 02:03:03', '2025-12-05', NULL, NULL, NULL),
(48, 58, 'pending', 0, '2025-12-05 06:20:30', '2025-12-29', NULL, NULL, NULL),
(49, 59, 'pending', 0, '2025-12-05 09:54:01', '2025-12-22', NULL, NULL, NULL),
(50, 60, 'pending', 0, '2025-12-06 05:42:09', '2026-01-03', NULL, NULL, NULL),
(51, 61, 'pending', 0, '2025-12-06 13:26:44', '2025-12-06', NULL, NULL, NULL),
(52, 62, 'pending', 0, '2025-12-06 14:21:59', '2025-12-06', NULL, NULL, NULL),
(53, 63, 'pending', 0, '2025-12-06 14:33:22', '2025-12-06', NULL, NULL, NULL),
(54, 64, 'pending', 0, '2025-12-11 23:07:01', '2025-12-12', NULL, NULL, NULL),
(55, 66, 'pending', 0, '2025-12-13 01:38:29', '2025-12-13', NULL, NULL, NULL),
(56, 67, 'pending', 0, '2025-12-13 02:53:34', '2025-12-13', NULL, NULL, NULL),
(57, 68, 'pending', 0, '2025-12-13 02:54:51', '2026-01-12', NULL, NULL, NULL),
(58, 69, 'pending', 0, '2025-12-13 02:55:20', '2025-12-13', NULL, NULL, NULL),
(59, 70, 'pending', 0, '2025-12-14 11:30:14', '2025-12-14', NULL, NULL, NULL),
(60, 71, 'pending', 0, '2025-12-14 11:50:20', '2025-12-18', NULL, NULL, NULL),
(61, 72, 'pending', 0, '2025-12-14 11:54:43', '2025-12-17', NULL, NULL, NULL),
(62, 73, 'pending', 0, '2025-12-15 03:28:45', '2025-12-15', 'jasdjsajsnjanjsa', 'sadsabjksadjks', 'ajdjsajkdsja'),
(63, 74, 'pending', 0, '2025-12-15 03:29:13', '2025-12-15', '', '', ''),
(64, 75, 'pending', 0, '2025-12-15 03:29:45', '2025-12-15', 'wedding', 'njldjlsajas', 'hjbdfbhbhdfbhjsd'),
(65, 77, 'pending', 0, '2025-12-15 03:50:03', '2025-12-19', 'wedding', '', ''),
(66, 78, 'pending', 0, '2025-12-15 03:53:40', '2025-12-15', 'wedding', 'tuy', 'wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww'),
(67, 79, 'pending', 0, '2025-12-15 03:57:20', '2025-12-15', 'birthday', 'TUY', 'make each table can fit 6 people then make the table round'),
(68, 80, 'pending', 0, '2025-12-15 04:07:31', '2025-12-17', 'wedding', 'sajkdbksabjkds', 'jksadhgsasda'),
(69, 81, 'pending', 0, '2025-12-15 04:13:49', '2025-12-15', 'wedding', 'TUY', 'make the table pax for 6'),
(70, 82, 'pending', 0, '2025-12-15 04:16:28', '2025-12-15', 'Birthday party', 'Nasugbu', 'make the food for 8 people'),
(71, 87, 'pending', 0, '2025-12-15 04:52:57', '2025-12-15', 'wedding', 'ivan', 'ivan'),
(72, 88, 'pending', 0, '2025-12-15 04:56:19', '2025-12-15', 'wedding', 'tuy', 'fjkjkfnjknjk'),
(73, 89, 'pending', 0, '2025-12-15 05:47:12', '2025-12-15', 'wedding', 'tuy', 'dtftfty'),
(74, 90, 'pending', 0, '2025-12-15 06:15:10', '2025-12-15', 'wedding', 'resort', ''),
(75, 91, 'pending', 0, '2025-12-15 07:09:59', '2025-12-15', 'birthday', 'TUY', 'none'),
(76, 94, 'pending', 0, '2025-12-15 07:49:53', '2025-12-15', 'wedding', 'tuy', 'a'),
(77, 95, 'pending', 0, '2025-12-15 09:06:07', '2025-12-15', 'halloween', 'putol', 'make the SERVING OF FOOD for 8-10 pax'),
(78, 96, 'pending', 0, '2025-12-15 12:22:32', '2025-12-15', 'wedding', 'Tuy', '10 pax for each food');

-- --------------------------------------------------------

--
-- Table structure for table `order_details`
--

CREATE TABLE `order_details` (
  `order_detail_id` int(11) NOT NULL,
  `order_id` int(11) DEFAULT NULL,
  `menu_id` int(11) DEFAULT NULL,
  `quantity` int(11) DEFAULT NULL,
  `item_options` varchar(255) DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `order_details`
--

INSERT INTO `order_details` (`order_detail_id`, `order_id`, `menu_id`, `quantity`, `item_options`) VALUES
(156, 35, 4293, 2, ''),
(157, 35, 4306, 1, ''),
(164, 38, 4302, 3, ''),
(165, 39, 4301, 1, ''),
(166, 40, 4309, 1, ''),
(167, 40, 4347, 1, ''),
(168, 40, 4362, 1, ''),
(169, 40, 4361, 1, ''),
(170, 40, 4356, 1, ''),
(171, 40, 4357, 1, ''),
(172, 40, 4355, 1, ''),
(173, 41, 4301, 5, ''),
(174, 42, 4305, 1, ''),
(175, 43, 4300, 1, ''),
(176, 43, 4301, 1, ''),
(177, 43, 4302, 1, ''),
(178, 43, 4305, 1, ''),
(179, 43, 4304, 1, ''),
(180, 43, 4303, 1, ''),
(181, 44, 4352, 7, ''),
(182, 44, 4357, 1, ''),
(183, 45, 4300, 1, ''),
(184, 45, 4301, 3, ''),
(185, 45, 4302, 1, ''),
(186, 46, 4321, 3, ''),
(187, 46, 4322, 2, ''),
(188, 47, 4357, 5, ''),
(189, 48, 4295, 1, ''),
(190, 48, 4352, 1, ''),
(191, 48, 4351, 1, ''),
(192, 48, 4350, 1, ''),
(193, 48, 4349, 1, ''),
(194, 49, 4296, 2, ''),
(195, 50, 4295, 1, ''),
(196, 50, 4357, 2, ''),
(197, 51, 4302, 1, ''),
(198, 52, 4335, 1, ''),
(199, 52, 4334, 1, ''),
(200, 52, 4336, 1, ''),
(201, 52, 4337, 1, ''),
(202, 52, 4338, 1, ''),
(203, 53, 4306, 3, ''),
(204, 53, 4307, 3, ''),
(205, 53, 4308, 3, ''),
(206, 53, 4309, 3, ''),
(207, 53, 4310, 3, ''),
(208, 53, 4311, 3, ''),
(209, 53, 4312, 3, ''),
(210, 54, 4297, 30, ''),
(211, 54, 4296, 1, ''),
(212, 54, 4295, 1, ''),
(213, 54, 4363, 4, ''),
(214, 54, 4364, 6, ''),
(215, 54, 4365, 5, ''),
(216, 54, 4366, 4, ''),
(217, 54, 4369, 18, ''),
(218, 54, 4371, 10, ''),
(219, 54, 4382, 4, ''),
(221, 54, 4372, 7, ''),
(222, 54, 4370, 1, ''),
(223, 54, 4368, 4, ''),
(224, 54, 4380, 2, ''),
(225, 54, 4379, 2, ''),
(226, 54, 4377, 4, ''),
(227, 54, 4378, 4, ''),
(228, 54, 4376, 9, ''),
(229, 54, 4375, 2, ''),
(231, 54, 4323, 1, ''),
(232, 55, 4296, 10, ''),
(233, 56, 4293, 1, ''),
(234, 56, 4294, 1, ''),
(235, 56, 4295, 1, ''),
(236, 57, 4294, 1, ''),
(237, 58, 4364, 3, ''),
(238, 58, 4373, 3, ''),
(239, 58, 4365, 2, ''),
(240, 58, 4375, 2, ''),
(241, 59, 4296, 1, ''),
(242, 59, 4295, 2, ''),
(243, 59, 4297, 1, ''),
(244, 59, 4302, 1, ''),
(245, 59, 4301, 2, ''),
(246, 59, 4300, 1, ''),
(247, 59, 4305, 1, ''),
(248, 59, 4304, 1, ''),
(249, 59, 4303, 1, ''),
(250, 59, 4298, 1, ''),
(251, 59, 4293, 1, ''),
(252, 59, 4294, 1, ''),
(253, 59, 4307, 1, ''),
(254, 59, 4306, 1, ''),
(255, 59, 4308, 1, ''),
(256, 59, 4309, 1, ''),
(257, 59, 4310, 1, ''),
(258, 59, 4311, 1, ''),
(259, 59, 4312, 1, ''),
(260, 59, 4313, 1, ''),
(261, 59, 4314, 1, ''),
(262, 59, 4315, 1, ''),
(263, 59, 4316, 1, ''),
(264, 59, 4317, 2, ''),
(265, 59, 4318, 3, ''),
(266, 59, 4319, 1, ''),
(267, 59, 4320, 1, ''),
(268, 59, 4321, 1, ''),
(269, 59, 4322, 1, ''),
(270, 59, 4323, 1, ''),
(271, 59, 4324, 1, ''),
(272, 59, 4325, 1, ''),
(273, 59, 4326, 1, ''),
(274, 59, 4327, 1, ''),
(275, 59, 4328, 1, ''),
(276, 59, 4329, 1, ''),
(277, 59, 4330, 1, ''),
(278, 59, 4331, 1, ''),
(279, 59, 4332, 1, ''),
(280, 59, 4333, 1, ''),
(281, 59, 4334, 1, ''),
(282, 59, 4335, 1, ''),
(283, 59, 4336, 1, ''),
(284, 59, 4337, 1, ''),
(285, 59, 4338, 1, ''),
(286, 59, 4339, 1, ''),
(287, 59, 4340, 1, ''),
(288, 59, 4341, 1, ''),
(289, 59, 4342, 1, ''),
(290, 59, 4343, 1, ''),
(291, 59, 4344, 1, ''),
(292, 59, 4345, 1, ''),
(293, 59, 4346, 1, ''),
(294, 59, 4347, 1, ''),
(295, 59, 4348, 1, ''),
(296, 59, 4349, 1, ''),
(297, 59, 4350, 1, ''),
(298, 59, 4351, 1, ''),
(299, 59, 4352, 1, ''),
(300, 59, 4353, 1, ''),
(301, 59, 4354, 1, ''),
(302, 59, 4355, 1, ''),
(303, 59, 4356, 1, ''),
(304, 59, 4357, 1, ''),
(305, 59, 4358, 1, ''),
(306, 59, 4359, 1, ''),
(307, 59, 4360, 1, ''),
(308, 59, 4361, 1, ''),
(309, 59, 4362, 1, ''),
(310, 59, 4363, 2, ''),
(311, 59, 4364, 4, ''),
(312, 59, 4366, 2, ''),
(313, 59, 4365, 2, ''),
(314, 59, 4367, 2, ''),
(315, 59, 4368, 2, ''),
(316, 59, 4370, 2, ''),
(317, 59, 4369, 2, ''),
(318, 59, 4371, 2, ''),
(319, 59, 4372, 2, ''),
(320, 59, 4373, 2, ''),
(322, 59, 4375, 2, ''),
(323, 59, 4376, 2, ''),
(324, 59, 4377, 2, ''),
(325, 59, 4378, 2, ''),
(326, 59, 4379, 2, ''),
(327, 59, 4380, 2, ''),
(329, 59, 4382, 1, ''),
(330, 60, 4302, 1, ''),
(331, 61, 4302, 1, ''),
(332, 62, 4378, 2, ''),
(333, 63, 4378, 3, ''),
(334, 64, 4378, 1, ''),
(335, 64, 4380, 1, ''),
(336, 65, 4366, 3, ''),
(337, 65, 4369, 2, ''),
(338, 66, 4296, 3, ''),
(339, 67, 4302, 3, ''),
(340, 67, 4301, 3, ''),
(341, 67, 4368, 3, ''),
(342, 67, 4373, 4, ''),
(343, 67, 4378, 5, ''),
(344, 68, 4372, 3, ''),
(345, 68, 4370, 4, ''),
(346, 68, 4376, 3, ''),
(347, 68, 4378, 17, ''),
(348, 69, 4295, 1, ''),
(349, 69, 4296, 1, ''),
(350, 69, 4297, 1, ''),
(351, 69, 4302, 1, ''),
(352, 69, 4303, 1, ''),
(353, 69, 4304, 1, ''),
(354, 69, 4305, 3, ''),
(355, 69, 4299, 1, ''),
(356, 69, 4300, 1, ''),
(357, 70, 4296, 1, ''),
(358, 70, 4297, 2, ''),
(359, 70, 4302, 2, ''),
(360, 70, 4301, 3, ''),
(361, 70, 4300, 1, ''),
(362, 71, 4297, 1, ''),
(363, 71, 4296, 1, ''),
(364, 71, 4370, 6, 'none'),
(365, 71, 4370, 6, 'knhdshvjnjjvsdjjsjbsjkdvjjsdnjvnsnnvcnncvncxnnndn'),
(366, 72, 4296, 1, ''),
(367, 72, 4297, 1, ''),
(368, 72, 4371, 1, 'color red'),
(369, 73, 4372, 1, 'color red'),
(370, 73, 4377, 72, '11cm bench for 10 people'),
(371, 74, 4293, 1, ''),
(372, 74, 4363, 1, 'green, round'),
(373, 75, 4293, 7, ''),
(374, 76, 4293, 2, ''),
(375, 76, 4363, 1, 'green, round'),
(376, 77, 4296, 1, ''),
(377, 77, 4295, 1, ''),
(378, 77, 4321, 1, ''),
(379, 77, 4322, 1, ''),
(380, 77, 4323, 1, ''),
(381, 77, 4363, 6, 'red'),
(382, 78, 4293, 5, '');

-- --------------------------------------------------------

--
-- Table structure for table `receipts`
--

CREATE TABLE `receipts` (
  `receipt_id` int(11) NOT NULL,
  `order_id` int(11) DEFAULT NULL,
  `amount_paid` float DEFAULT NULL,
  `status` varchar(50) DEFAULT 'pending',
  `payment_method` varchar(50) DEFAULT 'cash',
  `payment_status` varchar(50) DEFAULT 'pending',
  `service_charge` decimal(10,2) DEFAULT 0.00,
  `delivery_fee` decimal(10,2) DEFAULT 0.00,
  `deposit` decimal(10,2) DEFAULT 0.00,
  `remaining_balance` decimal(10,2) DEFAULT 0.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `receipts`
--

INSERT INTO `receipts` (`receipt_id`, `order_id`, `amount_paid`, `status`, `payment_method`, `payment_status`, `service_charge`, `delivery_fee`, `deposit`, `remaining_balance`) VALUES
(5, NULL, 6750, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(6, NULL, 800, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(7, NULL, 610, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(8, NULL, 1310, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(38, 38, 285, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(39, 39, 140, 'successful', 'cash', 'completed', 0.00, 0.00, 0.00, 0.00),
(40, 40, 585, 'successful', 'cash', 'completed', 0.00, 0.00, 0.00, 0.00),
(41, 41, 700, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(42, 42, 85, 'successful', 'online', 'failed', 0.00, 0.00, 0.00, 0.00),
(43, 43, 680, 'successful', 'cash', 'completed', 0.00, 0.00, 0.00, 0.00),
(44, 44, 225, 'pending', 'online', 'pending', 0.00, 0.00, 0.00, 0.00),
(45, 45, 645, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(46, 46, 340, 'successful', 'cash', 'completed', 0.00, 0.00, 0.00, 0.00),
(47, 47, 250, 'pending', 'card', 'pending', 0.00, 0.00, 0.00, 0.00),
(48, 48, 245, 'successful', 'online', 'completed', 0.00, 0.00, 0.00, 0.00),
(49, 49, 160, 'successful', 'cash', 'completed', 0.00, 0.00, 0.00, 0.00),
(50, 50, 200, 'successful', 'online', 'completed', 0.00, 0.00, 0.00, 0.00),
(51, 51, 95, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(52, 52, 420, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(53, 53, 4110, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(54, 54, 20800, 'pending', 'online', 'pending', 0.00, 0.00, 0.00, 0.00),
(55, 55, 800, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(56, 56, 370, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(57, 57, 120, 'successful', 'cash', 'failed', 0.00, 0.00, 0.00, 0.00),
(58, 58, 670, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(59, 59, 13420, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(60, 60, 95, 'pending', 'online', 'pending', 0.00, 0.00, 0.00, 0.00),
(61, 61, 95, 'pending', 'online', 'pending', 0.00, 0.00, 0.00, 0.00),
(62, 62, 220, 'pending', 'card', 'pending', 0.00, 0.00, 0.00, 0.00),
(63, 63, 330, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(64, 64, 250, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(65, 65, 1050, 'successful', 'cash', 'completed', 0.00, 0.00, 1050.00, 0.00),
(66, 66, 240, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(67, 67, 2045, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 0.00),
(68, 68, 3631, 'pending', 'cash', 'completed', 321.00, 100.00, 1000.00, 2631.00),
(69, 69, 1277, 'pending', 'cash', 'pending', 107.00, 100.00, 10000.00, -8723.00),
(70, 70, 1156, 'pending', 'cash', 'pending', 96.00, 100.00, 156.00, 0.00),
(71, 71, 750, 'pending', 'cash', 'pending', 0.00, 0.00, 0.00, 750.00),
(72, 72, 550, 'pending', 'cash', 'pending', 0.00, 0.00, 450.00, 100.00),
(73, 73, 5705.3, 'successful', 'cash', 'completed', 456.30, 179.00, 5705.30, 0.00),
(74, 74, 295, 'pending', 'cash', 'pending', 25.00, 20.00, 100.00, 195.00),
(75, 75, 2007, 'pending', 'cash', 'pending', 945.00, 12.00, 1000.00, 1007.00),
(76, 76, 440, 'successful', 'cash', 'completed', 40.00, 0.00, 440.00, 0.00),
(77, 77, 2291, 'pending', 'cash', 'pending', 1010.00, 271.00, 1000.00, 1291.00),
(78, 78, 8750, 'pending', 'card', 'pending', 7500.00, 500.00, 8000.00, 750.00);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`admin_id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `customers`
--
ALTER TABLE `customers`
  ADD PRIMARY KEY (`customer_id`);

--
-- Indexes for table `deliveries`
--
ALTER TABLE `deliveries`
  ADD PRIMARY KEY (`delivery_id`),
  ADD KEY `order_id` (`order_id`);

--
-- Indexes for table `feedback`
--
ALTER TABLE `feedback`
  ADD PRIMARY KEY (`feedback_id`),
  ADD KEY `order_id` (`order_id`);

--
-- Indexes for table `menu`
--
ALTER TABLE `menu`
  ADD PRIMARY KEY (`menu_id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`order_id`),
  ADD KEY `customer_id` (`customer_id`);

--
-- Indexes for table `order_details`
--
ALTER TABLE `order_details`
  ADD PRIMARY KEY (`order_detail_id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `menu_id` (`menu_id`);

--
-- Indexes for table `receipts`
--
ALTER TABLE `receipts`
  ADD PRIMARY KEY (`receipt_id`),
  ADD KEY `order_id` (`order_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin`
--
ALTER TABLE `admin`
  MODIFY `admin_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `customers`
--
ALTER TABLE `customers`
  MODIFY `customer_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=98;

--
-- AUTO_INCREMENT for table `deliveries`
--
ALTER TABLE `deliveries`
  MODIFY `delivery_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=49;

--
-- AUTO_INCREMENT for table `feedback`
--
ALTER TABLE `feedback`
  MODIFY `feedback_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `menu`
--
ALTER TABLE `menu`
  MODIFY `menu_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4399;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `order_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=79;

--
-- AUTO_INCREMENT for table `order_details`
--
ALTER TABLE `order_details`
  MODIFY `order_detail_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=383;

--
-- AUTO_INCREMENT for table `receipts`
--
ALTER TABLE `receipts`
  MODIFY `receipt_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=79;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `deliveries`
--
ALTER TABLE `deliveries`
  ADD CONSTRAINT `deliveries_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`order_id`) ON DELETE CASCADE;

--
-- Constraints for table `feedback`
--
ALTER TABLE `feedback`
  ADD CONSTRAINT `feedback_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`order_id`) ON DELETE CASCADE;

--
-- Constraints for table `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`customer_id`) REFERENCES `customers` (`customer_id`) ON DELETE CASCADE;

--
-- Constraints for table `order_details`
--
ALTER TABLE `order_details`
  ADD CONSTRAINT `order_details_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`order_id`) ON DELETE CASCADE,
  ADD CONSTRAINT `order_details_ibfk_2` FOREIGN KEY (`menu_id`) REFERENCES `menu` (`menu_id`) ON DELETE CASCADE;

--
-- Constraints for table `receipts`
--
ALTER TABLE `receipts`
  ADD CONSTRAINT `receipts_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`order_id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
