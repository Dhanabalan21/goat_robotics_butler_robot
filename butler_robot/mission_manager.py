from enum import Enum

from config import LOCATIONS


class MissionState(Enum):

    IDLE = 0

    GO_KITCHEN = 1

    WAIT_KITCHEN_CONFIRM = 2

    GO_TABLE = 3

    WAIT_TABLE_CONFIRM = 4

    RETURN_KITCHEN = 5

    RETURN_HOME = 6

    COMPLETED = 7


class MissionManager:

    def __init__(self):

        self.state = MissionState.IDLE

        self.current_table = None

    def start_order(self, table):

        self.current_table = table

        self.state = MissionState.GO_KITCHEN

    def kitchen_confirmed(self):

        self.state = MissionState.GO_TABLE

    def kitchen_timeout(self):

        self.state = MissionState.RETURN_HOME

    def table_confirmed(self):

        self.state = MissionState.RETURN_HOME

    def table_timeout(self):

        self.state = MissionState.RETURN_KITCHEN

    def completed(self):

        self.state = MissionState.COMPLETED
