
-- 1. Total number of students
SELECT COUNT(*) AS total_students
FROM students;


-- 2. Average final grade
SELECT ROUND(AVG(G3), 2) AS average_final_grade
FROM students;


-- 3. Highest and lowest final grades
SELECT
    MAX(G3) AS highest_grade,
    MIN(G3) AS lowest_grade
FROM students;


-- 4. Pass and fail count
-- Passing grade is 10 or above
SELECT
    CASE
        WHEN G3 >= 10 THEN 'Passed'
        ELSE 'Failed'
    END AS result,
    COUNT(*) AS total_students
FROM students
GROUP BY result;


-- 5. Gender-wise average performance
SELECT
    sex,
    ROUND(AVG(G3), 2) AS average_grade
FROM students
GROUP BY sex;


-- 6. Study-time-wise average performance
SELECT
    studytime,
    ROUND(AVG(G3), 2) AS average_grade
FROM students
GROUP BY studytime
ORDER BY studytime;


-- 7. Previous failures vs average final grade
SELECT
    failures,
    ROUND(AVG(G3), 2) AS average_grade
FROM students
GROUP BY failures
ORDER BY failures;


-- 8. Top 10 students based on final grade
SELECT
    age,
    sex,
    studytime,
    G1,
    G2,
    G3
FROM students
ORDER BY G3 DESC
LIMIT 10;
