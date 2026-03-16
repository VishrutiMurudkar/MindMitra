def detect_typing_stress(typing_time, message_length):

    if message_length == 0:
        return "normal"

    speed = message_length / typing_time

    if speed < 2:
        return "stress"

    elif speed < 4:
        return "anxiety"

    else:
        return "normal"