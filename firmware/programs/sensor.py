# Sensor node program. Use the same program on every sensor micro:bit.
# Extensions to add: radio-mesh (github.com/PythonProLT/microbitRadioMesh), Datalogger. micro:bit V2.
# (sensor_demo.py in this folder is a shorter demo that logs every second; use this one for a real deployment.)

# True = wipe the log when it fills up and keep recording. Leave it out (or False) to stop and keep the data when full.
sensornode.start(1, True)

# Optional: wipe the log once a day at 15:55, and from 16:00 on never wipe it (needs TIME and DATE to have been sent).
# sensornode.clear_log_at(15, 55)
# sensornode.keep_data_from(16, 0)

# On ONE motion-sensor node only (not a sonar node), also keep the clocks lined up by itself:
# sensornode.sync_every(10)

datalogger.set_column_titles("timestamp", "channel", "kind", "pin", "value", "ms")

# Log every SYNC heard, in the same columns as the sensor rows (the counting formulas in analysis/ read these rows).
def on_sync(sync_id, ms, hops):
    datalogger.log(datalogger.create_cv("timestamp", clock.date() + " " + clock.time()),
        datalogger.create_cv("channel", 0),
        datalogger.create_cv("kind", "sync"),
        datalogger.create_cv("pin", hops),
        datalogger.create_cv("value", sync_id),
        datalogger.create_cv("ms", ms))
sensornode.on_sync(on_sync)

def on_forever():
    if sensornode.sensor_triggered():
        datalogger.log(datalogger.create_cv("timestamp", clock.date() + " " + clock.time()),
            datalogger.create_cv("channel", sensornode.triggered_channel()),
            datalogger.create_cv("kind", sensornode.triggered_kind()),
            datalogger.create_cv("pin", sensornode.triggered_pin()),
            datalogger.create_cv("value", sensornode.triggered_reading()),
            datalogger.create_cv("ms", input.running_time()))
basic.forever(on_forever)
