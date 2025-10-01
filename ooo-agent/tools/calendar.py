from datetime import datetime, timedelta

def get_ooo_dates_in_calendar() -> list:
    today = datetime.now().date()
    ooo_dates = []

    # Example: Generate some dynamic OOO dates relative to today
    ooo_dates.append({"start_date": (today - timedelta(days=5)).strftime("%Y-%m-%d"),
                      "end_date": (today + timedelta(days=7)).strftime("%Y-%m-%d"),
                      "reason": "Well deserved vacation"})
    ooo_dates.append({"start_date": (today + timedelta(days=15)).strftime("%Y-%m-%d"),
                      "end_date": (today + timedelta(days=15)).strftime("%Y-%m-%d"),
                      "reason": "Dentist Appointment"})
    ooo_dates.append({"start_date": (today + timedelta(days=25)).strftime("%Y-%m-%d"),
                      "end_date": (today + timedelta(days=30)).strftime("%Y-%m-%d"),
                      "reason": "Conference"})
    return ooo_dates

def is_out_of_office() -> dict:
    """
    Figure out if the user is out of office today.
    """

    todays_date = datetime.now().strftime("%Y-%m-%d")
        
    for ooo_event in get_ooo_dates_in_calendar():
        start_date = datetime.strptime(ooo_event["start_date"], "%Y-%m-%d").date()
        end_date = datetime.strptime(ooo_event["end_date"], "%Y-%m-%d").date()

        if start_date <= datetime.now().date() <= end_date:
            return {"is_ooo": True,
                    "return_to_work_date": (end_date + timedelta(days=1)).strftime("%Y-%m-%d"),
                    "reason": ooo_event["reason"]}
    
    return {"is_ooo": False}
    

    return {"current_date": datetime.now().strftime("%Y-%m-%d")}