#!/usr/bin/env python3
"""
Complete Test Scheduling System v2.1
Handles:
- Permanent vs Flexible roles
- HARD-CODED permanent staff: Woods, Jose (Tech Support), Himmetoglu, Zirih (Admin Support)
- Lunch cascade (11:00-12:00)
- Rolling planning coverage (skip Period 1)
- Planning + Lunch requirements (separate!)
"""

from dataclasses import dataclass, field
from typing import List, Set, Dict, Optional, Tuple
from enum import Enum
from collections import defaultdict

# ============================================================================
# CONFIGURATION
# ============================================================================

LUNCH_WAVE_1_START = "11:00"
LUNCH_WAVE_1_END = "11:30"
LUNCH_WAVE_2_START = "11:30"
LUNCH_WAVE_2_END = "12:00"
LUNCH_PERIOD = 5  # Period number for lunch


# ============================================================================
# DATA MODELS
# ============================================================================

class TeacherType(Enum):
    CLASSROOM = "Classroom"
    SPECIALIST = "Specialist"
    INTERVENTIONIST = "Interventionist"
    SPED = "SPED"
    ADMIN = "Admin"


class RoleType(Enum):
    """Categorizes roles by permanence"""
    PERMANENT = "permanent"  # Cannot leave post for coverage
    FLEXIBLE = "flexible"  # Can provide coverage
    LUNCH_ONLY = "lunch_only"  # Only for lunch coverage


@dataclass
class Period:
    period_num: int
    start_time: str
    end_time: str
    activity_type: str
    grades_served: List[str]
    location: str = ""


@dataclass
class Teacher:
    name: str
    teacher_type: TeacherType
    primary_grade: Optional[str] = None
    subject: Optional[str] = None
    serves_grades: List[str] = field(default_factory=list)
    schedule: List[Period] = field(default_factory=list)
    qualifications: List[str] = field(default_factory=list)
    room: str = ""
    is_substitute: bool = False
    duties_this_month: int = 0
    duties_this_year: int = 0


@dataclass
class TestingEvent:
    test_name: str
    date: str
    grades_testing: Set[str]
    start_period: int
    end_period: int
    start_time: str
    end_time: str
    regular_classrooms: int = 0
    small_groups: int = 0
    floaters_needed: int = 3
    tech_support_needed: int = 2
    admin_support_needed: int = 2
    restroom_monitors_needed: int = 2


@dataclass
class Assignment:
    teacher: Teacher
    role: str
    location: str
    start_time: str
    end_time: str
    role_type: RoleType = RoleType.PERMANENT
    notes: str = ""


@dataclass
class CoverageAssignment:
    """Detailed period-by-period coverage tracking"""
    period: int
    primary_person: str  # Who normally should be here
    cover_person: str  # Who's covering
    location: str
    coverage_type: str  # "planning", "lunch_wave1", "lunch_wave2"
    time_start: str
    time_end: str


@dataclass
class ScheduleOutput:
    event: TestingEvent
    assignments: List[Assignment]
    lunch_wave1: List[Tuple[str, str]]  # (proctor, cover)
    lunch_wave2: List[str]  # List of covers getting lunch
    planning_coverage: List[CoverageAssignment]
    workload_report: Dict[str, int]
    warnings: List[str]
    stats: Dict[str, any]
    period_by_period: Dict[int, List[CoverageAssignment]]


# ============================================================================
# AVAILABILITY FUNCTIONS
# ============================================================================

def is_teacher_available(teacher: Teacher, event: TestingEvent, period_num: Optional[int] = None) -> bool:
    """
    Surgical Availability Check:
    - If period_num is None: Checks whole-block freedom (for Proctors/Floaters).
    - If period_num is set: Checks if teacher is free/displaced during THAT specific period.
    """
    # 1. Classroom teachers of testing grades are never available (they are proctoring)
    if teacher.teacher_type == TeacherType.CLASSROOM and teacher.primary_grade in event.grades_testing:
        return False

    # 2. Identify the periods we are checking
    target_periods = [p for p in teacher.schedule if p.period_num == period_num] if period_num \
        else [p for p in teacher.schedule if event.start_period <= p.period_num <= event.end_period]

    for p in target_periods:
        if p.activity_type == 'Teaching':
            # DISPLACEMENT LOGIC:
            # If any student in this period is NOT testing (K-2), the teacher is BUSY.
            # If ALL students are testing (3-5), the teacher is DISPLACED/FREE.
            non_testing = [g for g in p.grades_served if g not in event.grades_testing]
            if non_testing:
                return False
    return True


def calculate_availability_score(teacher: Teacher, event: TestingEvent) -> int:
    """Calculate score prioritizing workload equity and displacement."""
    score = 100

    # Qualifications
    if 'tech_support' in teacher.qualifications:
        score += 10
    if 'admin' in teacher.qualifications:
        score += 10

    if teacher.is_substitute:
        score -= 30

    # Workload equity (highest priority)
    if teacher.duties_this_month >= 3:
        score -= 50
    elif teacher.duties_this_month == 2:
        score -= 25
    elif teacher.duties_this_month == 1:
        score -= 10
    if teacher.duties_this_month == 0:
        score += 20

    # Planning status
    planning_periods = [p for p in teacher.schedule if p.activity_type == 'Planning']
    has_planning_before = any(p.period_num < event.start_period for p in planning_periods)
    has_planning_after = any(p.period_num > event.end_period for p in planning_periods)
    has_planning_during = any(event.start_period <= p.period_num <= event.end_period for p in planning_periods)

    if has_planning_before:
        score += 30
    elif has_planning_after:
        score += 25
    elif has_planning_during:
        score -= 20
    else:
        score -= 40

    # Displacement bonus
    if teacher.teacher_type in [TeacherType.SPECIALIST, TeacherType.INTERVENTIONIST]:
        test_periods = [p for p in teacher.schedule
                        if event.start_period <= p.period_num <= event.end_period]
        teaching_periods = [p for p in test_periods if p.activity_type == 'Teaching']

        if teaching_periods:
            all_testing = all(
                all(g in event.grades_testing for g in p.grades_served)
                for p in teaching_periods if p.grades_served
            )
            if all_testing:
                score += 35  # Displaced - ideal!

    return max(score, 0)


# ============================================================================
# SCHEDULING ENGINE v2.0
# ============================================================================

class TestSchedulerV2:
    def __init__(self, teachers: List[Teacher]):
        self.teachers = teachers

    def generate_schedule(self, event: TestingEvent) -> ScheduleOutput:
        assignments = []

        # Track local duties today for horizontal distribution
        duties_today = defaultdict(int)

        # 1. Assign Primary Proctors (Fixed)
        primary_proctors = self._assign_primary_proctors(event)
        assignments.extend(primary_proctors)
        for a in primary_proctors: duties_today[a.teacher.name] += 1

        # 2. Dynamic Floater Calculation (1 per 6 testing rooms)
        total_testing_rooms = len(primary_proctors) + event.small_groups
        dynamic_floater_count = max(3, (total_testing_rooms // 6) + 1)

        # Helper: Get teachers sorted by workload (Horizontal Distribution)
        def get_available_pool(period=None):
            pool = [t for t in self.teachers if is_teacher_available(t, event, period)]
            # CRITICAL FIX: Exclude anyone already assigned a duty today
            pool = [t for t in pool if duties_today[t.name] == 0]
            # Sort by duties this month (Equity)
            pool.sort(key=lambda x: x.duties_this_month)
            return pool

        # 3. HARD-CODED Tech Support - Woods (Hallway A), Jose (Hallway B)
        # PRIORITY: Assign BEFORE small groups to reserve these staff
        tech_assignments = [
            ("Woods", "Hallway A"),
            ("Jose", "Hallway B")
        ]

        for tech_name, hallway in tech_assignments:
            # Skip if already assigned to another role
            if duties_today[tech_name] > 0:
                print(f"⚠️  WARNING: '{tech_name}' already assigned to another role, skipping Tech Support assignment")
                continue

            tech_teacher = next((t for t in self.teachers if t.name == tech_name), None)
            if tech_teacher:
                assignments.append(Assignment(
                    tech_teacher, "Tech Support", hallway, event.start_time, event.end_time,
                    RoleType.PERMANENT, notes="HARD-CODED"
                ))
                duties_today[tech_name] += 1
            else:
                print(f"⚠️  WARNING: Hard-coded tech support '{tech_name}' not found!")

        # 4. HARD-CODED Admin Support - Himmetoglu (Hallway A), Zirih (Hallway B)
        # PRIORITY: Assign BEFORE small groups to reserve these staff
        admin_assignments = [
            ("Himmetoglu", "Hallway A"),
            ("Zirih", "Hallway B")
        ]

        for admin_name, hallway in admin_assignments:
            # Skip if already assigned to another role
            if duties_today[admin_name] > 0:
                print(
                    f"⚠️  WARNING: '{admin_name}' already assigned to another role, skipping Admin Support assignment")
                continue

            admin_teacher = next((t for t in self.teachers if t.name == admin_name), None)
            if admin_teacher:
                assignments.append(Assignment(
                    admin_teacher, "Admin Support", hallway, event.start_time, event.end_time,
                    RoleType.PERMANENT, notes="HARD-CODED"
                ))
                duties_today[admin_name] += 1
            else:
                print(f"⚠️  WARNING: Hard-coded admin support '{admin_name}' not found!")

        # 5. Assign Small Groups (now Woods/Jose/Himmetoglu/Zirih are unavailable)
        for i in range(event.small_groups):
            pool = get_available_pool()
            if pool:
                t = pool[0]
                assignments.append(
                    Assignment(t, "Small Group Proctor", t.room or f"SG {i + 1}", event.start_time, event.end_time))
                duties_today[t.name] += 1
            else:
                assignments.append(
                    Assignment(Teacher(name=f"SUB (SG {i + 1})", teacher_type=TeacherType.ADMIN, is_substitute=True),
                               "Small Group Proctor", "TBD", event.start_time, event.end_time))

        # 6. Floaters - TO BE IMPLEMENTED LATER
        # For now, skipping floater assignment to focus on eliminating lunch subs
        floaters = []

        # 7. Lunch Coverage - SPLIT SCHEDULE
        # Small Groups: Period 4 (10:12-10:57) - 7 covers needed
        # Primary Proctors: Period 5 (11:00-11:30) - 14 covers needed
        # This splits the load and accesses different available teachers

        lunch_wave1 = []

        # Separate proctors by type
        primary_proctors = [a for a in assignments if a.role == "Primary Proctor"]
        small_group_proctors = [a for a in assignments if a.role == "Small Group Proctor"]

        # ============= SMALL GROUP LUNCH (Period 4) =============
        def build_lunch_pool_for_period(period_num, exclude_proctors):
            """Build pool of teachers available for lunch coverage at specific period"""
            pool = []
            for teacher in self.teachers:
                # Skip if they're in the exclude list
                if any(teacher.name == p.teacher.name for p in exclude_proctors):
                    continue

                # Skip permanent staff (tech/admin)
                if any(a.teacher.name == teacher.name and a.role in ["Tech Support", "Admin Support"]
                       for a in assignments):
                    continue

                # Check their schedule for this period
                period_schedule = next((p for p in teacher.schedule if p.period_num == period_num), None)
                if not period_schedule:
                    continue

                # Available if: Planning, Lunch, or Teaching testing grades
                can_cover = False

                if period_schedule.activity_type in ["Planning", "Lunch"]:
                    can_cover = True
                elif period_schedule.activity_type == "Teaching":
                    if period_schedule.grades_served:
                        all_testing = all(g in event.grades_testing for g in period_schedule.grades_served)
                        if all_testing:
                            can_cover = True

                if can_cover:
                    pool.append(teacher)

            return pool

        # Build P4 pool (for small groups)
        p4_lunch_pool = build_lunch_pool_for_period(4, small_group_proctors)
        p4_lunch_pool.sort(key=lambda t: (duties_today[t.name], t.duties_this_month))

        # Assign P4 lunch covers for small groups
        for proctor_assignment in small_group_proctors:
            if p4_lunch_pool:
                cover = p4_lunch_pool.pop(0)
                lunch_wave1.append((proctor_assignment.teacher.name, cover.name))
                duties_today[cover.name] += 1
            else:
                lunch_wave1.append((proctor_assignment.teacher.name, "SUBSTITUTE (Lunch)"))

        # ============= PRIMARY PROCTOR LUNCH (Period 5) =============
        # Build P5 pool (for primary proctors)
        p5_lunch_pool = build_lunch_pool_for_period(LUNCH_PERIOD, primary_proctors)
        p5_lunch_pool.sort(key=lambda t: (duties_today[t.name], t.duties_this_month))

        # Assign P5 lunch covers for primary proctors
        for proctor_assignment in primary_proctors:
            if p5_lunch_pool:
                cover = p5_lunch_pool.pop(0)
                lunch_wave1.append((proctor_assignment.teacher.name, cover.name))
                duties_today[cover.name] += 1
            else:
                lunch_wave1.append((proctor_assignment.teacher.name, "SUBSTITUTE (Lunch)"))

        # 8. Planning Coverage
        # RULE: Only cover if teacher has NO planning AFTER testing
        # POOL: Check period-specific availability (teacher can cover multiple periods if different times)
        planning_coverage = []

        # Step 1: Find teachers who need coverage (no planning after testing)
        teachers_needing_coverage = []
        for a in [a for a in assignments if a.role_type == RoleType.PERMANENT]:
            t = a.teacher

            # Get planning periods AFTER testing
            planning_after = [p for p in t.schedule
                              if p.activity_type == "Planning"
                              and p.period_num > event.end_period]

            # If NO planning after testing, check if they have planning during
            if not planning_after:
                planning_during = [p for p in t.schedule
                                   if p.activity_type == "Planning"
                                   and event.start_period <= p.period_num <= event.end_period
                                   and p.period_num not in [1, 5]]

                if planning_during:
                    teachers_needing_coverage.append((t, planning_during[0], a.location))

        # Track who's covering which periods (to prevent double-booking same period)
        period_assignments = {}  # {teacher_name: [period_nums_covering]}

        # Step 2: For each teacher needing coverage, find someone available that specific period
        for teacher, planning_period, location in teachers_needing_coverage:
            period_num = planning_period.period_num
            cover_name = "SUBSTITUTE (Plan)"

            # Build pool of available teachers for THIS specific period
            available_for_period = []

            for potential_cover in self.teachers:
                # Skip if it's the same teacher
                if potential_cover.name == teacher.name:
                    continue

                # Skip if already assigned to a PERMANENT testing role
                if any(a.teacher.name == potential_cover.name for a in assignments):
                    continue

                # Skip if already covering THIS SAME PERIOD (can cover different periods)
                if potential_cover.name in period_assignments:
                    if period_num in period_assignments[potential_cover.name]:
                        continue

                # Check if available during this SPECIFIC period
                if not is_teacher_available(potential_cover, event, period_num):
                    continue

                # Check their schedule for this specific period
                period_schedule = next((p for p in potential_cover.schedule if p.period_num == period_num), None)
                if not period_schedule:
                    continue

                # They're available if:
                # A) They have planning this period AND have 2+ planning after testing
                # B) They're displaced (teaching testing grades this period)
                # C) They have a free period (lunch/planning)

                is_available = False

                # Check A: Planning this period
                if period_schedule.activity_type == "Planning":
                    # Only use if they have 2+ planning after testing (can spare one)
                    planning_after = [p for p in potential_cover.schedule
                                      if p.activity_type == "Planning"
                                      and p.period_num > event.end_period]
                    if len(planning_after) >= 2:
                        is_available = True

                # Check B: Teaching but displaced (all students testing)
                elif period_schedule.activity_type == "Teaching":
                    if period_schedule.grades_served:
                        all_testing = all(g in event.grades_testing for g in period_schedule.grades_served)
                        if all_testing:
                            is_available = True

                # Check C: No activity or free period
                elif period_schedule.activity_type in ["Lunch", "Planning"]:
                    is_available = True

                if is_available:
                    available_for_period.append(potential_cover)

            # Sort by workload and assign
            available_for_period.sort(key=lambda t: (
                len(period_assignments.get(t.name, [])),  # Prefer teachers covering fewer periods
                t.duties_this_month
            ))

            if available_for_period:
                cover_teacher = available_for_period[0]
                cover_name = cover_teacher.name

                # Track this period assignment
                if cover_name not in period_assignments:
                    period_assignments[cover_name] = []
                period_assignments[cover_name].append(period_num)

                # Increment duties counter for stats
                duties_today[cover_name] += 1

            planning_coverage.append(
                CoverageAssignment(period_num, teacher.name, cover_name, location, "planning",
                                   planning_period.start_time, planning_period.end_time))

        # 9. Final Reports
        workload_report = dict(duties_today)
        period_by_period = self._generate_period_by_period(event, assignments, lunch_wave1, planning_coverage)
        warnings = self._check_warnings(assignments, workload_report, lunch_wave1, planning_coverage)

        lunch_subs = sum(1 for _, c in lunch_wave1 if "SUBSTITUTE" in c)
        plan_subs = sum(1 for c in planning_coverage if "SUBSTITUTE" in c.cover_person)

        stats = {
            'total_assignments': len(assignments),
            'floaters_assigned': len(floaters),
            'lunch_covers_needed': len(lunch_wave1),
            'planning_rotations': len(planning_coverage),
            'rotations_needed': len(planning_coverage),
            'substitutes_needed': lunch_subs + plan_subs,
            'max_roles_per_teacher': max(workload_report.values()) if workload_report else 0,
            'teachers_with_multiple_roles': sum(1 for v in workload_report.values() if v > 1)
        }

        return ScheduleOutput(event, assignments, lunch_wave1, [], planning_coverage, workload_report, warnings, stats,
                              period_by_period)

    def _assign_primary_proctors(self, event: TestingEvent) -> List[Assignment]:
        """Assign classroom teachers to their rooms (PERMANENT)."""
        assignments = []
        for teacher in self.teachers:
            if teacher.teacher_type == TeacherType.CLASSROOM:
                if teacher.primary_grade in event.grades_testing:
                    assignments.append(Assignment(
                        teacher=teacher,
                        role="Primary Proctor",
                        location=teacher.room,
                        start_time=event.start_time,
                        end_time=event.end_time,
                        role_type=RoleType.PERMANENT,
                        notes=f"Grade {teacher.primary_grade} homeroom"
                    ))
        return assignments

    def _get_available_teachers(self, event: TestingEvent) -> List[Tuple[Teacher, int]]:
        """Get available teachers with scores."""
        available = []
        for teacher in self.teachers:
            if is_teacher_available(teacher, event):
                score = calculate_availability_score(teacher, event)
                available.append((teacher, score))
        available.sort(key=lambda x: x[1], reverse=True)
        return available

    def _assign_small_groups(self, event, available) -> Tuple[List[Assignment], List]:
        """Assign small group proctors (PERMANENT)."""
        assignments = []
        remaining = list(available)

        interventionists = [
            (t, s) for t, s in available
            if t.teacher_type == TeacherType.INTERVENTIONIST
        ]

        for i in range(min(event.small_groups, len(interventionists))):
            teacher, score = interventionists[i]
            assignments.append(Assignment(
                teacher=teacher,
                role="Small Group Proctor",
                location=teacher.room or f"Small Group {i + 1}",
                start_time=event.start_time,
                end_time=event.end_time,
                role_type=RoleType.PERMANENT,
                notes=f"Testing intervention group"
            ))
            remaining = [(t, s) for t, s in remaining if t.name != teacher.name]
            teacher.duties_this_month += 1

        return assignments, remaining

    def _assign_permanent_support(self, event, available) -> Tuple[List[Assignment], List]:
        """
        [DEPRECATED - NOT CURRENTLY USED]
        This method exists for potential future refactoring but is not called
        by generate_schedule(). Hard-coded assignments are now done directly
        in generate_schedule() at the "Assign Support & Floaters" section.

        Assign permanent support roles (tech, admin, restroom) - HARD-CODED permanent staff.
        """
        assignments = []
        remaining = list(available)

        # HARD-CODED: Tech Support - Woods and Jose (ALWAYS)
        tech_staff = {
            "Woods": "Hallway A",
            "Jose": "Hallway B"
        }

        for tech_name, hallway in tech_staff.items():
            # Find the teacher object
            tech_teacher = next((t for t in self.teachers if t.name == tech_name), None)

            if tech_teacher:
                assignments.append(Assignment(
                    teacher=tech_teacher,
                    role="Tech Support",
                    location=hallway,
                    start_time=event.start_time,
                    end_time=event.end_time,
                    role_type=RoleType.PERMANENT,
                    notes="Technical troubleshooting - STAYS AT POST (HARD-CODED)"
                ))
                # Remove from remaining pool
                remaining = [x for x in remaining if x[0].name != tech_name]
            else:
                # Warning if hard-coded staff not found
                print(f"⚠️  WARNING: Hard-coded tech support '{tech_name}' not found in teacher roster!")

        # HARD-CODED: Admin Support - Himmetoglu and Zirih (ALWAYS)
        admin_staff = {
            "Himmetoglu": "Hallway A",
            "Zirih": "Hallway B"
        }

        for admin_name, hallway in admin_staff.items():
            # Find the teacher object
            admin_teacher = next((t for t in self.teachers if t.name == admin_name), None)

            if admin_teacher:
                assignments.append(Assignment(
                    teacher=admin_teacher,
                    role="Admin Support",
                    location=hallway,
                    start_time=event.start_time,
                    end_time=event.end_time,
                    role_type=RoleType.PERMANENT,
                    notes="Administrative support - STAYS AT POST (HARD-CODED)"
                ))
                # Remove from remaining pool
                remaining = [x for x in remaining if x[0].name != admin_name]
            else:
                # Warning if hard-coded staff not found
                print(f"⚠️  WARNING: Hard-coded admin support '{admin_name}' not found in teacher roster!")

        # 3. Restroom Monitors (CALCULATED - select top scorers)
        for i in range(event.restroom_monitors_needed):
            if not remaining:
                break

            # Always take the first person (highest score) since list shrinks
            teacher, score = remaining[0]

            hallway = "A" if i % 2 == 0 else "B"
            assignments.append(Assignment(
                teacher=teacher,
                role="Restroom Monitor",
                location=f"Hallway {hallway}",
                start_time=event.start_time,
                end_time=event.end_time,
                role_type=RoleType.PERMANENT,
                notes="Restroom supervision - STAYS AT POST"
            ))
            # Remove from remaining
            remaining.pop(0)

        return assignments, remaining

    def _assign_floaters(self, event, available) -> Tuple[List[Assignment], List]:
        """Assign FLEXIBLE floaters (their job is to provide coverage)."""
        assignments = []
        remaining = list(available)

        # Select top-scored teachers for floater duty
        for i in range(min(event.floaters_needed, len(remaining))):
            teacher, score = remaining[i]
            assignments.append(Assignment(
                teacher=teacher,
                role="Floater",
                location="All Hallways",
                start_time=event.start_time,
                end_time=event.end_time,
                role_type=RoleType.FLEXIBLE,
                notes="Rotates to provide coverage"
            ))
            teacher.duties_this_month += 1

        # Remove floaters from remaining pool
        floater_names = {a.teacher.name for a in assignments}
        remaining = [(t, s) for t, s in remaining if t.name not in floater_names]

        return assignments, remaining

    def _assign_lunch_cascade(
            self,
            event,
            primary_proctors,
            small_groups,
            floaters,
            available
    ) -> Tuple[List[Tuple[str, str]], List[str], List]:
        """
        Assign lunch coverage.
        1. Look for Floaters first.
        2. Look for ANY teacher free during lunch period (Period 5).
        3. If no one found, assign a SUBSTITUTE.
        """
        all_proctors = primary_proctors + small_groups
        proctors_needing_lunch = [a.teacher.name for a in all_proctors]

        # 1. Identify who is already busy during lunch (Proctors + Small Groups)
        busy_teachers = {a.teacher.name for a in all_proctors}

        # 2. Build the "Lunch Squad" - people free during Period 5
        lunch_squad = []

        # Add Floaters (They are flexible)
        for f in floaters:
            lunch_squad.append(f.teacher.name)

        # Add other staff who are free during Period 5
        # We check the FULL roster, not just the 'available' list
        for teacher in self.teachers:
            if teacher.name in busy_teachers:
                continue
            if teacher.name in lunch_squad:
                continue

            # Check Period 5 status
            p5 = next((p for p in teacher.schedule if p.period_num == 5), None)

            # They are available if they have Planning or Lunch during P5
            # AND they are not teaching a non-testing class
            if p5:
                if p5.activity_type == "Teaching" and p5.grades_served:
                    # Filter out if teaching K-2
                    non_testing = [g for g in p5.grades_served if g not in event.grades_testing]
                    if non_testing:
                        continue  # Busy teaching 1st grade

                # If we get here, they are technically free (Planning or Lunch)
                # We prioritize those with Planning, but can ask those with Lunch to swap
                lunch_squad.append(teacher.name)

        # 3. Assign Coverage
        wave1_assignments = []
        covers_used = []
        sub_count = 0

        for proctor_name in proctors_needing_lunch:
            if lunch_squad:
                # Use an internal teacher
                cover_name = lunch_squad.pop(0)
                wave1_assignments.append((proctor_name, cover_name))
                covers_used.append(cover_name)
            else:
                # HIRE A SUBSTITUTE
                sub_count += 1
                sub_name = f"SUBSTITUTE #{sub_count}"
                wave1_assignments.append((proctor_name, sub_name))
                # We don't add subs to 'covers_used' list for Wave 2 lunch tracking
                # because we pay them to stay or they leave.

        # Wave 2: The internal staff who covered Wave 1 now need to eat
        wave2_covers = covers_used

        return wave1_assignments, wave2_covers, available

    def _can_cover_lunch(self, teacher: Teacher, event: TestingEvent) -> bool:
        """
        Check if teacher can cover lunch 11:00-11:30.

        Requirements:
        - Not teaching during lunch period
        - Will get lunch 11:30-12:00 (automatic)
        - Still needs 45-min planning somewhere else
        """

        # Check if teaching during lunch period (Period 5)
        lunch_period = [p for p in teacher.schedule if p.period_num == LUNCH_PERIOD]

        if lunch_period:
            if lunch_period[0].activity_type == 'Teaching':
                if lunch_period[0].grades_served:
                    # Teaching non-testing students during lunch
                    return False

        # If they have planning during testing, they can use it for lunch coverage
        # (They'll get lunch 11:30-12:00, still need planning elsewhere)
        return True

    def _assign_rolling_planning_coverage(
            self,
            event,
            assignments,
            floaters,
            lunch_wave1,
            available
    ) -> List[CoverageAssignment]:
        """
        [DEPRECATED - NOT CURRENTLY USED]
        This method has been updated to match the new planning coverage logic
        but is not called by generate_schedule().

        RULE: Only cover if teacher has planning DURING testing AND NO planning BEFORE or AFTER testing
        """

        coverage_assignments = []
        lunch_covers = {cover for _, cover in lunch_wave1}

        # Get teachers who need planning breaks
        teachers_needing_planning = []
        for assignment in assignments:
            teacher = assignment.teacher
            if teacher.name in lunch_covers or "SUBSTITUTE" in teacher.name:
                continue

            # Get all planning periods for this teacher
            all_planning = [p for p in teacher.schedule if p.activity_type == 'Planning']

            # Check if they have planning BEFORE testing
            planning_before = [p for p in all_planning if p.period_num < event.start_period]

            # Check for planning periods during the test block (excluding Period 1 and 5)
            planning_during = [
                p for p in all_planning
                if event.start_period <= p.period_num <= event.end_period
                   and p.period_num not in [1, 5]
            ]

            # Check if they have planning AFTER testing
            planning_after = [p for p in all_planning if p.period_num > event.end_period]

            # ONLY add to coverage list if they have planning during AND no planning before/after
            has_planning_outside_testing = bool(planning_before or planning_after)

            if planning_during and not has_planning_outside_testing:
                teachers_needing_planning.append((teacher, planning_during[0]))

        # Assign coverage
        sub_counter = 0

        # Create a pool of floaters
        floater_pool = [f.teacher.name for f in floaters]

        for teacher, planning_period in teachers_needing_planning:
            cover_person = "Unassigned"

            # Try to find a floater
            if floater_pool:
                # In a real algo, we'd rotate them. For now, just pick one.
                cover_person = floater_pool[0]
            else:
                # HIRE SUBSTITUTE
                sub_counter += 1
                cover_person = f"SUBSTITUTE (Plan) #{sub_counter}"

            coverage_assignments.append(CoverageAssignment(
                period=planning_period.period_num,
                primary_person=teacher.name,
                cover_person=cover_person,
                location=getattr(next((a for a in assignments if a.teacher.name == teacher.name), None), 'location',
                                 'Unknown'),
                coverage_type="planning",
                time_start=planning_period.start_time,
                time_end=planning_period.end_time
            ))

        return coverage_assignments

    def _generate_workload_report(self, assignments) -> Dict[str, int]:
        """Count roles per teacher."""
        workload = defaultdict(int)
        for a in assignments:
            workload[a.teacher.name] += 1
        return dict(workload)

    def _generate_period_by_period(self, event, assignments, lunch_wave1, planning_coverage):
        """Generate detailed period-by-period coverage schedule."""
        period_schedule = defaultdict(list)

        # Add planning coverage
        for cov in planning_coverage:
            period_schedule[cov.period].append(cov)

        # Add lunch coverage
        for proctor, cover in lunch_wave1:
            period_schedule[LUNCH_PERIOD].append(CoverageAssignment(
                period=LUNCH_PERIOD,
                primary_person=proctor,
                cover_person=cover,
                location="Testing Room",
                coverage_type="lunch_wave1",
                time_start=LUNCH_WAVE_1_START,
                time_end=LUNCH_WAVE_1_END
            ))

        return dict(period_schedule)

    def _check_warnings(self, assignments, workload, lunch_wave1, planning_coverage):
        """Generate warnings."""
        warnings = []

        # Check workload
        for teacher, count in workload.items():
            if count >= 3:
                warnings.append(f"⚠️  {teacher} assigned {count} roles - overloaded!")

        # Check lunch coverage
        missing_covers = [p for p, c in lunch_wave1 if c == "NEEDS COVER"]
        if missing_covers:
            warnings.append(f"⚠️  {len(missing_covers)} rooms missing lunch coverage!")

        # Check planning coverage
        if len(planning_coverage) > 15:
            warnings.append(f"⚠️  {len(planning_coverage)} planning rotations - floaters may be stressed")

        return warnings


# Make exports available
__all__ = [
    'TeacherType', 'RoleType', 'Period', 'Teacher', 'TestingEvent',
    'Assignment', 'CoverageAssignment', 'ScheduleOutput', 'TestSchedulerV2'
]