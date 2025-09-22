-- -----------------------------------------------------
--  View Event overview with venue (location) & organizer names
create view vw_EventOverview as
select
    Event.EventID as EventID,                               -- event id 
    Event.EventName as EventName,                           --  event name 
    Event.EventDate as EventDate,                           --  event date 
    Event.EventTime as EventTime,                           --  event time 
    
    Venue.VenueID as VenueID,                               -- venue id ort
    Venue.VenueName as VenueName,                           -- venue name ort
    Venue.VenueAddress as VenueAddress,                     --  venue address ort
    Venue.VenueCapacity as VenueCapacity,                   -- venue capacity -location
    
    Organizer.OrganizerID as OrganizerID,                   --  organizer id 
    Organizer.OrganizerName as OrganizerName,               -- organizer name 
    Organizer.OrganizerContact as OrganizerContact          --  Organizer contact info
    
from Event
join Venue ON Event.VenueID = Venue.VenueID
join Organizer ON Event.OrganizerID = Organizer.OrganizerID;

-- -----------------------------------------------------
--  View Ticket sales per event (count, sum, avg)

create view vw_TicketSalesPerEvent as
select
    Event.EventID as EventID,                               --  event id
    Event.EventName as EventName,                           --  event name 
    COUNT(Ticket.TicketID) as TicketsSoldCount,             --  how many tickets

    coalesce(SUM(Ticket.Price), 0) as TotalRevenue,         --  total revenue -Daramad
    
    case
        when COUNT(Ticket.TicketID) = 0 then NULL     -- If no tickets had been sold
        else ROUND(AVG(Ticket.Price), 2)
    end AS AverageTicketPrice                              -- avg price 
    
from Event
left join Ticket ON Ticket.EventID = Event.EventID
group by Event.EventID, Event.EventName;

-- -----------------------------------------------------
-- View Participation summary per participant

create view vw_ParticipationSummary as
select
    Participant.ParticipantID as ParticipantID,             -- participant id
    Participant.FirstName as FirstName,                     -- Participant first name 
    Participant.LastName as LastName,                       -- Participant last name 
    Participant.Email as Email,                             -- Participant email 
    
    COUNT(Ticket.TicketID) as TicketsBoughtCount,           -- Number of tickets purchased(kharidari shodeh ) 
    COUNT(distinct Ticket.EventID) as DistinctEventsCount,  --  Number of unique events attended(sherkat kardeh)
    
    case
		when COUNT(Ticket.TicketID) = 0 then 1   -- 1 if no tickets Has not bought(kharidan)
		else 0   
    end as HasNoTickets
                                                           
from Participant
left join Ticket ON Ticket.ParticipantID = Participant.ParticipantID
group by Participant.ParticipantID, Participant.FirstName, Participant.LastName, Participant.Email;