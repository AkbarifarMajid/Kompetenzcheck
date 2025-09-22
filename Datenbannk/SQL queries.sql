/* ===========================================================
   a) Liste aller Veranstaltungen mit deren Datum, Zeit und Veranstaltungsort anzeigen
=========================================================== */
select
    vw_EventOverview.EventID,
    vw_EventOverview.EventName,
    vw_EventOverview.EventDate,
    vw_EventOverview.EventTime,
    vw_EventOverview.VenueID,
    vw_EventOverview.VenueName,
    vw_EventOverview.VenueAddress,
    vw_EventOverview.VenueCapacity,
    vw_EventOverview.OrganizerID,
    vw_EventOverview.OrganizerName
from vw_EventOverview
order by vw_EventOverview.EventDate, vw_EventOverview.EventTime;

/* ===========================================================
   b) Teilnehmer einer bestimmten Veranstaltung anzeigen
=========================================================== */
select
    Event.EventID,
    Event.EventName,
    Participant.ParticipantID,
    Participant.FirstName,
    Participant.LastName,
    Participant.Email
    
from Ticket
join Event on Ticket.EventID = Event.EventID
join Participant on Ticket.ParticipantID = Participant.ParticipantID
-- where Event.EventName = 'Event5'   --  target event or by eventID
where Event.EventID = 1
order by Participant.LastName, Participant.FirstName;

/* ===========================================================
    c) Gesamteinnahmen einer Veranstaltung berechnen.
=========================================================== */
select
    vw_TicketSalesPerEvent.EventID,
    vw_TicketSalesPerEvent.EventName,
    vw_TicketSalesPerEvent.TotalRevenue
from vw_TicketSalesPerEvent
order by vw_TicketSalesPerEvent.TotalRevenue desc;

/* ===========================================================
  d) Veranstaltungsorte und deren Kapazitäten anzeigen.
=========================================================== */
select
    Venue.VenueID,
    Venue.VenueName,
    Venue.VenueAddress,
    Venue.VenueCapacity
from Venue
order by Venue.VenueCapacity desc, Venue.VenueName;

/* ===========================================================
	e) Teilnehmer anzeigen, die an mehreren Veranstaltungen teilnehmen.(more than 1)
=========================================================== */
select
    vw_ParticipationSummary.ParticipantID,
    vw_ParticipationSummary.FirstName,
    vw_ParticipationSummary.LastName,
    vw_ParticipationSummary.Email,
    vw_ParticipationSummary.DistinctEventsCount
    
from vw_ParticipationSummary
where vw_ParticipationSummary.DistinctEventsCount > 1 --  who are in more than 1 event.
order by vw_ParticipationSummary.DistinctEventsCount desc,
         vw_ParticipationSummary.LastName,
         vw_ParticipationSummary.FirstName;
         
/* ===========================================================
	f) Durchschnittlicher Ticketpreis pro Veranstaltung berechnen.
=========================================================== */
select
    vw_TicketSalesPerEvent.EventID,
    vw_TicketSalesPerEvent.EventName,
    vw_TicketSalesPerEvent.AverageTicketPrice
from vw_TicketSalesPerEvent
order by vw_TicketSalesPerEvent.AverageTicketPrice desc;

/* ===========================================================
g) Veranstaltungen eines bestimmten Organisators auflisten.
=========================================================== */
select
    vw_EventOverview.EventID,
    vw_EventOverview.EventName,
    vw_EventOverview.EventDate,
    vw_EventOverview.EventTime,
    vw_EventOverview.OrganizerID,
    vw_EventOverview.OrganizerName
from vw_EventOverview
-- where vw_EventOverview.OrganizerName = 'Org2'   
where vw_EventOverview.OrganizerID = 1 
order by vw_EventOverview.EventDate, vw_EventOverview.EventTime;

/* ===========================================================
h) Teilnehmer anzeigen, die noch keine Tickets gekauft haben.
=========================================================== */
select
    vw_ParticipationSummary.ParticipantID,
    vw_ParticipationSummary.FirstName,
    vw_ParticipationSummary.LastName,
    vw_ParticipationSummary.Email
    
from vw_ParticipationSummary
where vw_ParticipationSummary.HasNoTickets = 1
order by vw_ParticipationSummary.LastName, vw_ParticipationSummary.FirstName;

/* ===========================================================
i) Gesamtanzahl der verkauften Tickets pro Veranstaltung anzeigen.
=========================================================== */
select
    vw_TicketSalesPerEvent.EventID,
    vw_TicketSalesPerEvent.EventName,
    vw_TicketSalesPerEvent.TicketsSoldCount
    
from vw_TicketSalesPerEvent
order by vw_TicketSalesPerEvent.TicketsSoldCount desc,
         vw_TicketSalesPerEvent.EventName;
         
/* ===========================================================
    j) Liste der Veranstaltungen an einem bestimmten Veranstaltungsort abrufen.
=========================================================== */
select
    vw_EventOverview.EventID,
    vw_EventOverview.EventName,
    vw_EventOverview.EventDate,
    vw_EventOverview.EventTime,
    vw_EventOverview.VenueID,
    vw_EventOverview.VenueName
    
from vw_EventOverview
-- where vw_EventOverview.VenueName = 'Hall-D' 
where vw_EventOverview.EventID = 1
order by vw_EventOverview.EventDate, vw_EventOverview.EventTime;