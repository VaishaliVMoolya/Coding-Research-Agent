from datetime import datetime


class ToolLogger:

    def __init__(self):
        self.logs = []

    def log(self, tool_name, arguments):

        entry = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "tool": tool_name,
            "arguments": arguments,
        }

        self.logs.append(entry)

        print(f"[LOG] {entry['time']} | {tool_name} | {arguments}")


logger = ToolLogger()