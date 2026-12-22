-- ==========================================
-- STUDENT QUERIES
-- ==========================================
-- SELECT students
SELECT * FROM students;
-- INSERT student
INSERT INTO students
(student_id, name, final_year, fine)
VALUES
('ST009', 'New Student', 1, 0);
-- UPDATE student
UPDATE students
SET name = 'Updated Name'
WHERE student_id = 'ST009';
-- DELETE student
DELETE FROM students
WHERE student_id = 'ST009';
-- ==========================================
-- EQUIPMENT QUERIES
-- ==========================================
-- SELECT equipment
SELECT * FROM equipment;
-- INSERT equipment
INSERT INTO equipment
(code, name, quantity, borrowed)
VALUES
('EQ106-11', 'Arduino Board', 5, 0);
-- UPDATE equipment
UPDATE equipment
SET quantity = 8
WHERE code = 'EQ106-11';
-- DELETE equipment
DELETE FROM equipment
WHERE code = 'EQ106-11';
