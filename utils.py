from datetime import datetime, date, time
from sqlalchemy import Time, cast
from sqlalchemy.sql import func
from models import db, Customer, Reservation

def get_available_times(target_date=None):
    """
    Get available time slots using SQL query for efficiency.
    """
    if target_date is None:
        target_date = datetime.now().date()
    
    # Define all possible time slots
    all_time_slots = [
        time(17, 0, 0),  # 5:00:00
        time(18, 0, 0),  # 6:00:00
        time(19, 0, 0),  # 7:00:00
        time(20, 0, 0),  # 8:00:00
        time(21, 0, 0),  # 9:00:00
        time(22, 0, 0),  # 10:00:00
        time(23, 0, 0),  # 11:00:00
    ]
    
    # Get booked times for the date in one query
    booked_times = Reservation.query.with_entities(Reservation.time)\
        .filter_by(date=target_date)\
        .all()
    
    # Flatten the list
    booked_times = [bt[0] for bt in booked_times]
    
    # Filter available times
    available_times = []
    for slot in all_time_slots:
        if slot not in booked_times:
            available_times.append(slot.strftime("%H:%M:%S"))
    
    return available_times