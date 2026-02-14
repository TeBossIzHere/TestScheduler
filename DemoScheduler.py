#!/usr/bin/env python3
"""
Demo: Test Scheduling System
Shows complete schedule generation for Grades 3-5 Reading STAAR
"""

import sys

sys.path.append('/home/claude')

from test_scheduler import (
    Teacher, TeacherType, Period, TestingEvent, TestSchedulerV2
)


# ============================================================================
# SAMPLE TEACHER DATA (from master schedules)
# ============================================================================

def create_teacher_roster():
    """Create sample teacher roster based on actual schedule data."""

    teachers = []

    teachers.append(Teacher(
        name="Goodson",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KC",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Planning", []),
            Period(7, "12:39", "1:24", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Kaun",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KD",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["K"]),
            Period(6, "11:50", "12:35", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Berveen",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KE",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Bulut",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KF",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Pallen",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KA",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Teaching", ["K"]),
            Period(7, "12:39", "1:24", "Teaching", ["K"]),
            Period(8, "1:28", "2:13", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Blanco",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KB",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Gatling",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="1",
        room="1C",
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Teaching", ["1"]),
            Period(4, "10:27", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Zuri",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="1",
        room="1D",
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Teaching", ["1"]),
            Period(4, "10:27", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["1"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Sharifova",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="1",
        room="1E",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["1"]),
            Period(4, "10:27", "10:57", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Medrano",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="1",
        room="1A",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1"]),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:27", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["1"]),
            Period(6, "11:50", "12:35", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Avci",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="1",
        room="1B",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1"]),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:27", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Ayari",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="1",
        room="1F",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["1"]),
            Period(4, "10:37", "10:57", "Lunch", []),  # Adjusted for 1F's specific lunch offset
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Ramirez",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="2",
        room="2C",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["2"]),
            Period(2, "8:34", "9:19", "Teaching", ["2"]),
            Period(3, "9:23", "10:08", "Teaching", ["2"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:31", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Villacorta",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="2",
        room="2D",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["2"]),
            Period(2, "8:34", "9:19", "Teaching", ["2"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["2"]),
            Period(5, "11:01", "11:31", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Huynh",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="2",
        room="2A",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["2"]),
            Period(2, "8:34", "9:19", "Teaching", ["2"]),
            Period(3, "9:23", "10:08", "Teaching", ["2"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:31", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["2"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Ahmed",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="2",
        room="2B",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["2"]),
            Period(2, "8:34", "9:19", "Teaching", ["2"]),
            Period(3, "9:23", "10:08", "Teaching", ["2"]),
            Period(4, "10:12", "10:57", "Teaching", ["2"]),
            Period(5, "11:01", "11:31", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["2"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Arslan",
        teacher_type=TeacherType.SPECIALIST,
        subject="Technology",
        serves_grades=["K", "1", "2", "3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:57", "Teaching", ["3"]),
            Period(5, "11:01", "11:46", "Teaching", ["1"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Rojas",
        teacher_type=TeacherType.SPECIALIST,
        subject="STEM",
        serves_grades=["K", "1", "2", "3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:57", "Teaching", ["2"]),
            Period(5, "11:01", "11:46", "Teaching", ["1"]),
            Period(6, "11:50", "12:35", "Teaching", ["K"]),
            Period(7, "12:39", "1:24", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Liza So",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Math Lab",
        serves_grades=["1", "2"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1"]),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Teaching", ["2"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["2"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Chiu",
        teacher_type=TeacherType.SPECIALIST,
        subject="Music",
        serves_grades=["K", "1", "2", "3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["2"]),
            Period(4, "10:12", "10:57", "Teaching", ["K"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["1"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Malghas",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="PreK",
        room="PreK-A",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["PreK"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["PreK"]),
            Period(4, "10:12", "10:42", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Mendez",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="3",
        room="3A (113)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["3"]),
            Period(2, "8:34", "9:19", "Teaching", ["3"]),
            Period(3, "9:23", "10:08", "Teaching", ["3"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["3"]),
            Period(7, "12:39", "1:24", "Teaching", ["3"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Ashraf",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="3",
        room="3B (118)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["3"]),
            Period(2, "8:34", "9:19", "Teaching", ["3"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["3"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["3"]),
        ],
        duties_this_month=1  # Already has duty this month
    ))

    teachers.append(Teacher(
        name="Rizwana",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="3",
        room="3C (116)",
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Teaching", ["3"]),
            Period(3, "9:23", "10:08", "Teaching", ["3"]),
            Period(4, "10:12", "10:57", "Teaching", ["3"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["3"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Gallardo",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="3",
        room="3D (115)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["3"]),
            Period(2, "8:34", "9:19", "Teaching", ["3"]),
            Period(3, "9:23", "10:08", "Teaching", ["3"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["3"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Marwa M.",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="4",
        room="4A (117)",
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Teaching", ["4"]),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Teaching", ["4"]),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Femi",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="4",
        room="4B (120)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["4"]),
            Period(2, "8:34", "9:19", "Teaching", ["4"]),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Chang",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="4",
        room="4C (122)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["4"]),
            Period(2, "8:34", "9:19", "Teaching", ["4"]),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Teaching", ["4"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Fuselier-Neal",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="4",
        room="4D (119)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["4"]),
            Period(2, "8:34", "9:19", "Teaching", ["4"]),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Teaching", ["4"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Amoor",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="5",
        room="5A (124)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),  # Actually intervention but simplified
            Period(2, "8:34", "9:19", "Teaching", ["5"]),
            Period(3, "9:23", "10:08", "Teaching", ["5"]),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="DeLaCruz",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="5",
        room="5B (121)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),
            Period(2, "8:34", "9:19", "Teaching", ["5"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Teaching", ["5"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=1  # Already has 1 duty
    ))

    teachers.append(Teacher(
        name="Rutherford",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="5",
        room="5C (126)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),
            Period(2, "8:34", "9:19", "Teaching", ["5"]),
            Period(3, "9:23", "10:08", "Teaching", ["5"]),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Teaching", ["5"]),
            Period(6, "11:50", "12:35", "Lunch", []),
            Period(7, "12:39", "1:24", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Washington",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="5",
        room="5D (125)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),
            Period(2, "8:34", "9:19", "Teaching", ["5"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Teaching", ["5"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Hagi",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Dyslexia",
        serves_grades=["1", "2", "3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["3"]),
            Period(2, "8:34", "9:19", "Teaching", ["4"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["2"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["5"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Jose",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Science (3rd)",
        qualifications=["tech_support", "hallway_backup"],
        room="217 (STEM #2)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["3"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["3"]),
            Period(4, "10:12", "10:57", "Teaching", ["3"]),
            Period(5, "11:01", "11:46", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Ozen (Tech)",
        teacher_type=TeacherType.SPECIALIST,
        subject="Technology",
        qualifications=["tech_support", "hallway_backup"],
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["4"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Goodson",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KC",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Planning", []),
            Period(7, "12:39", "1:24", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Kaun",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KD",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Teaching", ["K"]),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Berveen",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KE",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Bulut",
        teacher_type=TeacherType.CLASSROOM,
        primary_grade="K",
        room="KF",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["K"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:42", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["K"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Malghas",
        teacher_type=TeacherType.SPECIALIST,
        subject="Support/PreK",
        serves_grades=["PreK", "K"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["PreK"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["PreK"]),
            Period(4, "10:12", "10:57", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Rasheed",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Science (4th)",
        serves_grades=["3", "4", "5"],
        room="110 (Science Room)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["4"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["4"]),
            Period(5, "11:01", "11:46", "Teaching", ["4"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Hankins",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Resource",
        serves_grades=["1", "2", "3", "4"],
        room="219 (Social Studies)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["1", "3"]),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["1", "2"]),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["3"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Borche",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Resource",
        serves_grades=["3", "4", "5"],
        room="127 (Computer Lab)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["4"]),
            Period(2, "8:34", "9:19", "Teaching", ["4"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["5"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="AlSaadi",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="GT/5th Science",
        serves_grades=["4", "5"],
        room="226 (Art Room)",
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["5"]),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["5"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Wu",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Resource",
        serves_grades=["5"],
        room="228 (Resource)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),
            Period(2, "8:34", "9:19", "Teaching", ["5"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Osman",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="SPED Math",
        serves_grades=["3", "4", "5"],
        room="123 (Rasheed's room)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["4", "3"]),
            Period(2, "8:34", "9:19", "Teaching", ["4", "3"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Teaching", ["5"]),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="VanDerKarr",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="SPED",
        serves_grades=["3", "4", "5"],
        room="229 (Music Room)",
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),
            Period(2, "8:34", "9:19", "Teaching", ["5"]),
            Period(3, "9:23", "10:08", "Teaching", ["4", "3"]),
            Period(4, "10:12", "10:57", "Teaching", ["4"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Teaching", ["1"]),
            Period(7, "12:39", "1:24", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Danayak",
        teacher_type=TeacherType.SPECIALIST,
        subject="Support",
        serves_grades=["K", "1", "2"],  # Works with non-testing grades
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Teaching", ["2"]),
            Period(4, "10:12", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Hill",
        teacher_type=TeacherType.SPECIALIST,
        subject="Support",
        serves_grades=["K", "1", "2"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["K"]),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Teaching", ["2"]),
            Period(5, "11:01", "11:46", "Lunch", []),
        ],
        duties_this_month=2  # Already has 2 duties (should avoid using!)
    ))

    teachers.append(Teacher(
        name="Linscomb",
        teacher_type=TeacherType.SPECIALIST,
        subject="PE",
        serves_grades=["1", "2", "3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5", "1"]),
            Period(2, "8:34", "9:19", "Teaching", ["1"]),
            Period(3, "9:23", "10:08", "Teaching", ["5", "K"]),
            Period(4, "10:12", "10:57", "Teaching", ["4", "3"]),
            Period(5, "11:01", "11:46", "Planning", []),
            Period(6, "11:50", "12:35", "Lunch", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Adams",
        teacher_type=TeacherType.SPECIALIST,
        subject="PE",
        serves_grades=["1", "2", "3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5", "1"]),
            Period(2, "8:34", "9:19", "Teaching", ["1", "K"]),
            Period(3, "9:23", "10:08", "Teaching", ["5", "2"]),
            Period(4, "10:12", "10:57", "Teaching", ["4", "3"]),
            Period(5, "11:01", "11:46", "Lunch", []),
            Period(6, "11:50", "12:35", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Ozen (Tech)",
        teacher_type=TeacherType.SPECIALIST,
        subject="Technology",
        qualifications=["tech_support", "hallway_backup"],
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Lunch", []),
            Period(5, "11:01", "11:46", "Teaching", ["4"]),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Himmetoglu",
        teacher_type=TeacherType.ADMIN,
        qualifications=["admin", "lead"],
        schedule=[
            Period(1, "7:45", "3:15", "Admin", [])  # Dedicated to Admin duty
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Zirih",
        teacher_type=TeacherType.ADMIN,
        qualifications=["admin", "lead"],
        schedule=[
            Period(1, "7:45", "3:15", "Admin", [])
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Woods",
        teacher_type=TeacherType.SPECIALIST,
        subject="Tech Support",
        qualifications=["tech_support", "hallway_priority"],
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Duty", []),  # Assigned Hallway
            Period(5, "11:01", "11:46", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Samana",
        teacher_type=TeacherType.INTERVENTIONIST,
        subject="Resource",
        serves_grades=["3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Teaching", ["5"]),
            Period(2, "8:34", "9:19", "Teaching", ["5", "3"]),
            Period(3, "9:23", "10:08", "Teaching", ["4"]),
            Period(4, "10:12", "10:57", "Teaching", ["5"]),
            Period(5, "11:01", "11:46", "Teaching", ["4"]),
            Period(6, "11:50", "12:35", "Lunch", []),
            Period(7, "12:39", "1:24", "Planning", []),
        ],
        duties_this_month=0
    ))

    teachers.append(Teacher(
        name="Alam",
        teacher_type=TeacherType.SPECIALIST,
        subject="Support",
        serves_grades=["3", "4", "5"],
        schedule=[
            Period(1, "7:45", "8:30", "Planning", []),
            Period(2, "8:34", "9:19", "Planning", []),
            Period(3, "9:23", "10:08", "Planning", []),
            Period(4, "10:12", "10:57", "Planning", []),
            Period(5, "11:01", "11:46", "Planning", []),
        ],
        duties_this_month=0
    ))

    return teachers


def print_schedule(output):
    """
    Helper function to pretty-print the generated schedule.
    """
    print("\n" + "=" * 100)
    print(f"FINAL SCHEDULE FOR: {output.event.test_name}")
    print(f"Date: {output.event.date}")
    print("=" * 100)

    # 1. PRIMARY ASSIGNMENTS
    print(f"\n{'TEACHER':<20} {'ROLE':<25} {'LOCATION':<20} {'NOTES'}")
    print("-" * 100)

    # Sort by Role then Location for readability
    sorted_assignments = sorted(output.assignments, key=lambda x: (x.role, x.location))

    for assign in sorted_assignments:
        print(f"{assign.teacher.name:<20} {assign.role:<25} {assign.location:<20} {assign.notes}")

    # 2. LUNCH CASCADE
    print("\n" + "-" * 100)
    print("LUNCH SCHEDULE (Cascading Waves)")
    print("-" * 100)
    print(f"Wave 1 (11:00-11:30) - Covers deployed to rooms:")
    for proctor, cover in output.lunch_wave1:
        print(f"  • {cover:<20} covers {proctor} (Room)")

    print(f"\nWave 2 (11:30-12:00) - Covers take their lunch:")
    if output.lunch_wave2:
        print(f"  • {', '.join(output.lunch_wave2)}")
    else:
        print("  • None")

    # 3. PLANNING COVERAGE
    print("\n" + "-" * 100)
    print("PLANNING PERIOD COVERAGE (Rolling)")
    print("-" * 100)
    print(f"{'PERIOD':<8} {'TEACHER':<20} {'COVERED BY':<20} {'LOCATION'}")

    # Sort by period
    sorted_planning = sorted(output.planning_coverage, key=lambda x: x.period)

    if sorted_planning:
        for cover in sorted_planning:
            print(f"P{cover.period:<7} {cover.primary_person:<20} {cover.cover_person:<20} {cover.location}")
    else:
        print("No planning coverage needed or assigned.")

    # 4. WARNINGS
    if output.warnings:
        print("\n" + "!" * 100)
        print("CRITICAL WARNINGS:")
        for w in output.warnings:
            print(f"  {w}")
        print("!" * 100)

    # 5. STATS
    print("\n" + "=" * 100)
    print("SCHEDULE STATISTICS")
    for key, value in output.stats.items():
        print(f"  • {key.replace('_', ' ').title()}: {value}")
    print("=" * 100)


# ============================================================================
# RUN DEMO
# ============================================================================

def main():
    print()
    print("=" * 90)
    print("TEST SCHEDULING SYSTEM - WORKING PROTOTYPE")
    print("=" * 90)
    print()

    # Create teacher roster
    teachers = create_teacher_roster()

    print(f"Loaded {len(teachers)} teachers")
    print()

    # Create test event (matching the second sample schedule)
    event = TestingEvent(
        test_name="Reading STAAR INTERIM (Grades 3-5)",
        date="Tuesday, February 10, 2026",
        grades_testing={"3", "4", "5"},
        start_period=1,
        end_period=7,
        start_time="7:45",
        end_time="12:35",
        regular_classrooms=12,  # 4 per grade
        small_groups=7,  # 2 for grade 3, 2 for grade 4, 3 for grade 5
        floaters_needed=3,
        tech_support_needed=2,
        admin_support_needed=2,
        restroom_monitors_needed=2
    )

    # Create scheduler and generate schedule
    scheduler = TestSchedulerV2(teachers)
    output = scheduler.generate_schedule(event)

    # Print results
    print_schedule(output)

    print()
    print("=" * 90)
    print("ANALYSIS")
    print("=" * 90)
    print()
    print("✓ Algorithm prioritizes teachers with:")
    print("  - Low current workload (duties_this_month)")
    print("  - Planning periods AFTER test (no rotation needed)")
    print("  - Appropriate grade-level compatibility")
    print()
    print("✓ Workload equity enforced:")
    print("  - Teachers with 0 duties: +20 bonus points")
    print("  - Teachers with 1 duty: -10 penalty")
    print("  - Teachers with 2 duties: -25 penalty")
    print("  - Teachers with 3+ duties: -50 penalty (avoid!)")
    print()
    print("✓ Planning coverage types:")
    print("  - ROTATION: Floater temporarily covers (NO COST)")
    print("  - SUBSTITUTE: Actual sub hired for post-test period (COSTS MONEY)")
    print()
    print("✓ Substitute usage minimized:")
    print("  - Planning after test: +25 points (ideal - no cost)")
    print("  - Planning during test: -20 points (rotation needed - no cost)")
    print("  - No planning nearby: -40 points (substitute needed - COSTLY)")
    print()
    print(
        f"Result: {output.stats['planning_rotations']} rotations (handled by {sum(1 for a in output.assignments if 'Floater' in a.role)} floaters)")
    print(f"        {output.stats['substitutes_needed']} substitutes (actual hires)")
    multi_role_count = sum(1 for count in output.workload_report.values() if count >= 2)
    print(f"        {multi_role_count} teachers with 2+ roles")
    print(f"        {output.stats['max_roles_per_teacher']} max roles for any teacher")
    print()


if __name__ == "__main__":
    main()