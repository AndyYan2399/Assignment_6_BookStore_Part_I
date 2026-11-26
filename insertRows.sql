PRAGMA foreign_keys = ON;
BEGIN TRANSACTION;

INSERT INTO category (categoryId, categoryName, categoryImage) VALUES
(1, 'Biographies', 'biographies-category.jpg'),
(2, 'Learn to Play', 'learn-to-play-category.jpg'),
(3, 'Music Theory', 'music-theory-category.jpg'),
(4, 'Scores and Collections', 'scores-and-collections-category.jpg');

INSERT INTO book (bookId, categoryId, title, author, isbn, price, image, readNow) VALUES
(1, 1, 'Beethoven: Anguish and Triumph', 'Jan Swafford', '9780618054749', 24.99, 'beethoven.jpg', 0),
(2, 1, 'Life', 'Keith Richards with James Fox', '9780316128568', 13.99, 'life.jpg', 1),
(3, 1, 'Duke: A Life of Duke Ellington', 'Terry Teachout', '9781592407491', 21.99, 'duke.jpg', 0),
(4, 1, 'Clapton: The Autobiography', 'Eric Clapton', '9780767925365', 18.99, 'clapton.jpg', 0),
(5, 2, 'Hal Leonard Guitar Method Book 1', 'Will Schmid and Greg Koch', '9780793512454', 10.99, 'guitar-method.jpg', 1),
(6, 2, 'Hal Leonard Ukulele Method Book 1', 'Lil'' Rev', '9780634079863', 9.99, 'ukulele-one.jpg', 1),
(7, 2, 'Hal Leonard Ukulele Method Book 2', 'Lil'' Rev', '9781423416173', 9.99, 'ukulele-two.jpg', 0),
(8, 3, 'Music Theory For Dummies', 'Michael Pilhofer and Holly Day', '9781119575511', 22.99, 'theory-for-dummies.jpg', 1),
(9, 3, 'The Jazz Theory Book', 'Mark Levine', '9781457101557', 29.99, 'jazz-theory.jpg', 1),
(10, 3, 'Music Theory for Guitarists', 'Tom Kolb', '9780634066511', 24.99, 'guitar-theory.jpg', 0),
(11, 4, 'The Real Book: Volume I (C Edition)', 'Various', '9780634060380', 39.99, 'real-book-one.jpg', 0),
(12, 4, 'The Real Book: Volume II (C Edition)', 'Various', '9780634060212', 39.99, 'real-book-two.jpg', 0),
(13, 4, 'The Real Christmas Book (C Edition)', 'Various', '9781423433873', 34.99, 'real-christmas.jpg', 0);

COMMIT;
