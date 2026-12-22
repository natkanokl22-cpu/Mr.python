time_str = 9

hh, mm = map(int, time_str.split(':'))
hh = hh % 12 * 30

minute_angle = mm * 6
hour_angle = hh * 30 + mm * 0.5
diff = abs(hour_angle - minute_angle)
if diff > 180:
    diff = 360 - diff
print("มุมห่างกัน =", diff, "องศา")