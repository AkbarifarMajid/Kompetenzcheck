-- -----------------------------------------------------
-- Insert Venues
INSERT INTO Venue (VenueName, VenueAddress, VenueCapacity) VALUES
('Hall-A', 'Graz-10', 100),
('Hall-B', 'wien-15 ', 200),
('Hall-C', 'Fonsdorf-22', 150),
('Hall-D', 'Feldkirchen By Graz', 120),
('Hall-E', 'Linz 18', 300),
('Hall-F', 'Salzburg 36', 250);
-- -----------------------------------------------------
-- Insert Organizers
INSERT INTO Organizer (OrganizerName, OrganizerContact) VALUES
('Org1', 'Org1@gmail.com-0681 10000000'),
('Org2', 'Org2@gmail.com-0681 10000000'),
('Org3', 'Org3@gmail.com-0681 10000000'),
('Org4', 'Org4@gmail.com-0681 10000000'),
('Org5', 'Org5@gmail.com-0681 10000000'),
('Org6', 'Org6@gmail.com-0681 10000000');

-- -----------------------------------------------------
--  Insert  Events
INSERT INTO Event (EventName, EventDate, EventTime, VenueID, OrganizerID) VALUES
('Event1', '2025-01-01', '10:30:00', 1, 1),
('Event2', '2025-01-02', '11:45:00', 2, 2),
('Event3', '2025-01-03', '12:00:00', 3, 3),
('Event4', '2025-01-04', '13:10:00', 4, 4),
('Event5', '2025-01-05', '14:30:00', 5, 5),
('Event6', '2025-01-06', '15:45:00', 6, 6),
('Event7', '2025-01-07', '16:15:00', 1, 2),
('Event8', '2025-01-08', '17:35:00', 2, 3),
('Event9', '2025-01-09', '18:00:00', 3, 4);
-- -----------------------------------------------------

-- Insert Participants
INSERT INTO Participant (FirstName, LastName, Email) VALUES
('Majid', 'Akbarifar', 'majid@gmail.com'),
('Maryam', 'Jalali', 'maryam@gmail.com'),
('Thomas', 'Müller', 'thomas@gmail.com'),
('Sam', 'Smith', 'sam@gmail.com'),
('Emma', 'Lokas', 'ali@gmail.com'),
('Sara', 'Ahmadi', 'sara@gmail.com'),
('Mila', 'Leon', 'Mila@gmail.com'),
('Elias', 'Hosseini', 'Elias@gmail.com'),
('Neda', 'Theo', 'neda@gmail.com'),
('Noah', 'Moradi', 'Noah@gmail.com'),
('Lara', 'Schmidt', 'lara@gmail.com'),
('Lia', 'Ghasemi', 'lia@gmail.com'),
('Matteo', 'Henry', 'Matteo@gmail.com'),
('Elham', 'Nikzad', 'elham@gmail.com'),
('Leni', 'Kazemi', 'Leni@gmail.com');

-- -----------------------------------------------------
-- Insert Tickets

INSERT INTO Ticket (EventID, ParticipantID, Price) VALUES
(1, 1, 53.00), (1, 2, 57.00), (1, 3, 50.00),
(2, 4, 67.00), (2, 5, 60.00), (2, 6, 60.00),
(3, 7, 75.00), (3, 8, 70.00), (3, 9, 70.00),
(4, 10, 80.00), (4, 11, 80.00), (4, 12, 80.00),
(5, 13, 90.00), (5, 14, 90.00), (5, 15, 90.00),
(6, 1, 100.00), (6, 2, 100.00), (6, 3, 100.00),
(7, 4, 55.00), (7, 5, 55.00), (7, 6, 55.00),
(8, 7, 65.00), (8, 8, 65.00), (8, 9, 65.00),
(9, 10, 75.00), (9, 11, 75.00), (9, 12, 75.00),
(9, 13, 75.00), (9, 14, 75.00), (9, 15, 75.00);

