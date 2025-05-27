-- create the database
CREATE DATABASE membership_system;

USE `membership_system`;

-- create different tables
CREATE TABLE MEMBER (
    student_num CHAR(10) PRIMARY KEY, -- e.g. '2023-12345'
    member_username VARCHAR(30) NOT NULL UNIQUE,
    member_password VARCHAR(20) NOT NULL,
    fname VARCHAR(50) NOT NULL,
    mname VARCHAR(50),
    lname VARCHAR(50) NOT NULL,
    course VARCHAR(100),
    sex ENUM('M', 'F') NOT NULL
);

CREATE TABLE ORGANIZATION (
    org_id VARCHAR(20) PRIMARY KEY,
    org_username VARCHAR(30) NOT NULL UNIQUE,
    org_password VARCHAR(20) NOT NULL,
    org_name VARCHAR(100) NOT NULL
);

CREATE TABLE FEE (
    fee_id CHAR(30) PRIMARY KEY,
    description VARCHAR(50),
    amount DECIMAL(10, 2) NOT NULL,
    date_paid DATE,
    payment_deadline DATE,
    student_num CHAR(10),
    org_id VARCHAR(20),
    FOREIGN KEY (student_num) REFERENCES MEMBER(student_num) ON DELETE SET NULL,
    FOREIGN KEY (org_id) REFERENCES ORGANIZATION(org_id) ON DELETE SET NULL
);

CREATE TABLE SERVES (
    student_num CHAR(10),
    org_id VARCHAR(20),
    role VARCHAR(50),
    committee VARCHAR(50),
    status ENUM('Active', 'Inactive', 'Expelled', 'Suspended', 'Alumni') ,
    academic_year VARCHAR(9), -- e.g. '2024-2025'
    academic_sem ENUM('1st', '2nd', 'Midyear'),
    PRIMARY KEY (student_num, org_id, academic_year, academic_sem), -- composite primary key
    FOREIGN KEY (student_num) REFERENCES MEMBER(student_num) ON DELETE CASCADE,
    FOREIGN KEY (org_id) REFERENCES ORGANIZATION(org_id) ON DELETE CASCADE
);

-- insert rows
INSERT INTO MEMBER VALUES
('2023-00001', 'bruhmomentum_', 'hashedpass1', 'Bruhmo', 'M', 'Entum', 'BS Computer Science', 'M'),
('2023-00002', 'mariabanga_', 'hashedpass2', 'Maria', NULL, 'Banga', 'BS Civil Engineering', 'F'),
('2023-00005', 'jeoff_asf_cute', 'hashedpass3', 'Jeoff', NULL, 'CuteConde', 'BS Statistics', 'M'),
('2023-00003', 'yvie_lution', 'hashedpass3', 'Yvie', 'H', 'Samonte', 'BS Computer Science', 'F'), 
('2023-00006', 'kira_kira', 'hashedpass3', 'Kiara', 'Y', 'Santos', 'BS Sociology', 'F'),
('2023-00004', 'nicshey', 'hashedpass3', 'Nicole', NULL, 'Palma', 'BS Agricultural Biotechnology', 'F'),
('2022-00001', 'jb__', 'hashedpass7', 'Justin', 'D', 'Bieber', 'BS Computer Science', 'M'),
('2022-00002', 'sara_g', 'hashedpass8', 'Sara', NULL, 'Ginto', 'BS Economics', 'F'),
('2022-00003', 'mema_lngz', 'hashedpass9', 'Mori', NULL, 'Mem', 'BS Civil Engineering', 'M'),
('2022-00004', 'dyosaa_14', 'hashedpass10', 'Kaye', 'P', 'Hernandez', 'BS Psychology', 'F'),
('2022-00005', 'shawty', 'hashedpass11', 'Marlon', NULL, 'Devanadera', 'BS Accounting', 'M'),
('2022-00006', 'business_minded_guy', 'hashedpass12', 'Patrick', NULL, 'Starfish', 'BS Business Administration', 'M');


INSERT INTO ORGANIZATION VALUES
('ORG001', 'comscicuteaw', 'orgpass1', 'Computer Science Cuties'),
('ORG002', 'hellow127_nanaman', 'orgpass2', 'Hello 127 Guild'),
('ORG003', 'smapsarap', 'orgpass2', 'SMAP ORG');


INSERT INTO FEE VALUES
('FEE005', 'Membership fee', 145.00, '2024-06-15', '2025-06-14', '2023-00006', 'ORG002'),
('FEE006', 'Event fee', 180.00, '2023-07-01', '2023-07-15', '2023-00005', 'ORG003'),
('FEE007', 'Late payment', 120.00, NULL, '2023-05-20', '2023-00004', 'ORG002'), 
('FEE008', 'Membership fee', 155.00, '2024-08-10', '2025-08-09', '2023-00003', 'ORG003'),
('FEE009', 'Event fee', 210.00, '2023-09-12', '2023-09-25', '2023-00002', 'ORG003'),
('FEE010', 'Late payment', 130.00, '2023-10-05', '2025-10-04', '2023-00001', 'ORG003'),
('FEE011', 'Membership fee', 140.00, '2024-11-20', '2025-11-19', '2023-00004', 'ORG001'),
('FEE012', 'Event fee', 190.00, NULL, '2023-12-01', '2023-00006', 'ORG002'),
('FEE013', 'Late payment', 135.00, '2023-03-30', '2025-03-29', '2023-00005', 'ORG002'),
('FEE014', 'Membership fee', 148.00, '2024-01-10', '2025-01-09', '2023-00002', 'ORG003');


INSERT INTO SERVES VALUES
('2023-00001', 'ORG001', 'President', 'Executive', 'Active', '2024-2025', '1st'),
('2023-00002', 'ORG001', 'Vice President', 'Executive', 'Active', '2024-2025', '1st'),
('2023-00002', 'ORG001', 'Member', 'Member', 'Inactive', '2024-2025', '2nd'),
('2023-00003', 'ORG002', 'Member', 'Events', 'Inactive', '2024-2025', '2nd'),
('2023-00004', 'ORG002', 'Muse', 'Events', 'Active', '2024-2025', '2nd'),
('2023-00005', 'ORG001', 'Treasurer', 'Finance', 'Active', '2024-2025', 'Midyear'),
('2023-00006', 'ORG001', 'Escort', 'Finance', 'Active', '2024-2025', 'Midyear'),
('2022-00001', 'ORG001', 'Escort', 'Finance', 'Active', '2023-2024', '2nd'),
('2022-00002', 'ORG003', 'Vice President', 'Executive', 'Active', '2024-2025', '1st'),
('2022-00003', 'ORG002', 'Member', 'Events', 'Inactive', '2024-2025', '2nd'),
('2022-00004', 'ORG002', 'Muse', 'Events', 'Inactive', '2024-2025', '2nd'),
('2022-00005', 'ORG003', 'Treasurer', 'Finance', 'Active', '2024-2025', 'Midyear'),
('2022-00006', 'ORG001', 'President', 'Finance', 'Active', '2023-2024', '1st');

-- presents all the students details na same ng same sa student member and status (may org or wala)
SELECT M.student_num, M.fname, M.lname, S.org_id, S.role, S.committee, S.status FROM MEMBER M LEFT JOIN SERVES S ON M.student_num = S.student_num;

-- members, roles, and org
SELECT M.student_num, M.fname, M.lname, S.Role, O.org_name FROM MEMBER M JOIN SERVES S ON M.student_num = S.student_num JOIN ORGANIZATION O ON S.org_id = O.org_id;

-- presents student num, role, org id, name where it presents all the id
SELECT S.student_num, S.Role, O.org_id, O.org_name FROM SERVES S RIGHT JOIN ORGANIZATION O ON S.org_id = O.org_id;

-- savepoint
START TRANSACTION;

-- delete all fee details for all fees paid in the latest year
DELETE FROM FEE WHERE YEAR(date_paid) = ( SELECT YEAR(latest_date) FROM 
(SELECT MAX(date_paid) AS latest_date FROM FEE) AS sub );

-- changes/updates course of student with student num 2023-00001 to BS Cute 
UPDATE MEMBER SET course = 'BS Cute' WHERE student_num = '2023-00001';

-- changes amount of fee with fee id FEE003 to 1000
UPDATE FEE SET amount = 1000 WHERE fee_id = 'FEE003';

-- delete student 2023-00006
DELETE FROM MEMBER WHERE student_num = '2023-00006';

-- remove org002
DELETE FROM ORGANIZATION WHERE org_id = 'ORG002';

-- rollback changes
ROLLBACK;
