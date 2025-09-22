-- create database if it already exists
create database info_mgmt;
use info_mgmt;

-- -----------------------------------------------------
-- Table Venue - places where events happen
create table Venue (
    VenueID int auto_increment primary key,          --  Unique ID 
    VenueName VARCHAR(100) NOT NULL,                 --  Name 
    VenueAddress VARCHAR(200) NOT NULL,              --  Address 
    VenueCapacity INT NOT NULL CHECK (VenueCapacity > 0) -- Capacity must be >0 
);

-- -----------------------------------------------------
--  Table Organizer - who organizes events
create table Organizer (
    OrganizerID int auto_increment primary key,      -- Unique ID 
    OrganizerName VARCHAR(100) NOT NULL,             -- Name
    OrganizerContact VARCHAR(100) NOT NULL           -- Contact info
);

-- -----------------------------------------------------
-- Table Event events themselves (khode enevt)
create table Event (
    EventID int auto_increment primary key,          --  Unique ID
    EventName VARCHAR(100) NOT NULL,                 --  Name of event 
    EventDate DATE NOT NULL,                         --  Date 
    EventTime TIME NOT NULL,                         --  Time 
    VenueID INT NOT NULL,                            --  FK to Venue 
    OrganizerID INT NOT NULL,                        --  FK to Organizer 
    FOREIGN KEY (VenueID) REFERENCES Venue(VenueID),
    FOREIGN KEY (OrganizerID) REFERENCES Organizer(OrganizerID)
);
-- -----------------------------------------------------
-- Table Participant -people who attend(sherkat mikonanad

create table Participant (
    ParticipantID int auto_increment primary key,    --  Unique ID 
    FirstName VARCHAR(50) NOT NULL,                  --  First name 
    LastName VARCHAR(50) NOT NULL,                   --  Last name 
    Email VARCHAR(100) NOT NULL UNIQUE               --  must be unique
);
-- -----------------------------------------------------
--  Table Ticket (connects participant & event)
create table Ticket (
    TicketID int auto_increment primary key,         --  Unique ID 
    EventID INT NOT NULL,                            --  FK to Event Event
    ParticipantID INT NOT NULL,                      --  FK to Participant 
    Price DECIMAL(10,2) NOT NULL CHECK (Price >= 0), --  Ticket price 
    FOREIGN KEY (EventID) REFERENCES Event(EventID),
    FOREIGN KEY (ParticipantID) REFERENCES Participant(ParticipantID)
);

