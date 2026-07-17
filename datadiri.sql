-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Jul 17, 2026 at 07:33 AM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `datadiri`
--

-- --------------------------------------------------------

--
-- Table structure for table `tabel_orang`
--

CREATE TABLE `tabel_orang` (
  `id` int NOT NULL,
  `nama` varchar(100) DEFAULT NULL,
  `umur` int DEFAULT NULL,
  `jenis_kelamin` enum('Laki-laki','Perempuan') DEFAULT NULL,
  `alamat` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tabel_orang`
--

INSERT INTO `tabel_orang` (`id`, `nama`, `umur`, `jenis_kelamin`, `alamat`) VALUES
(3, 'sutarni', 68, 'Perempuan', 'Kediri'),
(4, 'sujiwo', 50, 'Laki-laki', 'Malang'),
(7, 'Nunung', 40, 'Perempuan', 'Malang'),
(12, 'sutarno', 50, 'Laki-laki', 'Jl. Veteran No.2, Penanggungan, Klojen, Malang'),
(13, 'sutrisno', 65, 'Laki-laki', 'Jl. Pangeran Limboro, Alun-alun Contong, Kec. Bubutan, Surabaya'),
(15, 'Marni', 49, 'Perempuan', 'Jl. Margonda Raya No.358, Kemiri Muka, Kecamatan Beji, Kota Depok');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tabel_orang`
--
ALTER TABLE `tabel_orang`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tabel_orang`
--
ALTER TABLE `tabel_orang`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
