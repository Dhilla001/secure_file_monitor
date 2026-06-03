from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
import psutil

import hash_engine
import policy_engine
import logger

class FileMonitorHandler(FileSystemEventHandler):

    def get_process_name(self):
        try:
            return psutil.Process(os.getpid()).name()
        except:
            return "Unknown"

    def handle_event(self, event_type, src_path, dest_path=None):

        """
        if not any(src_path.endswith(ext) for ext in config.FILE_TYPES_TO_MONITOR):
            return
        """          # Currently monitoring all file types, can be enabled for specific types, modify /config.py for file type list

        file_hash = hash_engine.calculate_hash(src_path)

        risk, reasons = policy_engine.calculate_risk(event_type, src_path, dest_path)

        process_name = self.get_process_name()

        log_message = f"""
Event: {event_type}
Source: {src_path}
Destination: {dest_path}
Process: {process_name}
Hash: {file_hash}
Risk Score: {risk}
Reasons: {", ".join(reasons)}
"""

        logger.log_event(log_message)

        if risk >= 50:
            logger.alert(log_message)

    def on_created(self, event):
        if not event.is_directory:
            self.handle_event("created", event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            self.handle_event("modified", event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            self.handle_event("deleted", event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            self.handle_event("moved", event.src_path, event.dest_path)


def start_monitor(path):
    observer = Observer()
    event_handler = FileMonitorHandler()

    observer.schedule(event_handler, path, recursive=True)
    observer.start()

    print(f"Monitoring started on: {path}")

    try:
        while True:
            pass
    except KeyboardInterrupt:
        observer.stop()

    observer.join()