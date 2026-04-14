import sys
import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QSpinBox, QTextEdit, QPushButton, QTableWidget, QTableWidgetItem
)
from PyQt5.QtCore import Qt


class TeamMaker(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("랜덤 조 편성기")
        self.setGeometry(100, 100, 800, 400)

        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout()

        # 왼쪽 입력 영역
        input_layout = QVBoxLayout()

        self.group_label = QLabel("조 개수:")
        self.group_spin = QSpinBox()
        self.group_spin.setMinimum(1)
        self.group_spin.setMaximum(100)

        self.member_label = QLabel("맴버 목록 (줄바꿈, 공백 또는 , 로 구분):")
        self.member_input = QTextEdit()

        self.generate_btn = QPushButton("조 편성")
        self.generate_btn.clicked.connect(self.generate_teams)

        input_layout.addWidget(self.group_label)
        input_layout.addWidget(self.group_spin)
        input_layout.addWidget(self.member_label)
        input_layout.addWidget(self.member_input)
        input_layout.addWidget(self.generate_btn)

        # 오른쪽 결과 영역
        self.result_table = QTableWidget()
        self.result_table.setColumnCount(0)
        self.result_table.setRowCount(0)

        main_layout.addLayout(input_layout, 1)
        main_layout.addWidget(self.result_table, 2)

        self.setLayout(main_layout)

    def generate_teams(self):
        raw_text = self.member_input.toPlainText()
        members = self.parse_members(raw_text)

        group_count = self.group_spin.value()
        if group_count < 1 or not members:
            return

        random.shuffle(members)

        # 조 편성: round robin 방식
        teams = [[] for _ in range(group_count)]
        for i, member in enumerate(members):
            teams[i % group_count].append(member)

        self.display_teams(teams)

    def parse_members(self, text):
        text = text.replace(',', '\n').replace(' ', '\n')
        lines = text.splitlines()
        members = [name.strip() for name in lines if name.strip()]
        return members

    def display_teams(self, teams):
        self.result_table.clear()
        self.result_table.setColumnCount(len(teams))
        max_members = max(len(team) for team in teams)
        self.result_table.setRowCount(max_members)

        for col, team in enumerate(teams):
            self.result_table.setHorizontalHeaderItem(col, QTableWidgetItem(f"{col + 1}조"))
            for row, member in enumerate(team):
                self.result_table.setItem(row, col, QTableWidgetItem(member))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TeamMaker()
    window.show()
    sys.exit(app.exec_())
