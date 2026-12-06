% ============================================================
% Логическое программирование в SWI-Prolog
% Файл: knowledge_base.pl (кодировка UTF-8)
% ============================================================

:- discontiguous student/1.
:- discontiguous completed/2.
:- discontiguous requires/2.

% ------------------------------------------------------------
% Исходная база знаний
% ------------------------------------------------------------

% students and courses
student(aida).
student(miras).
student(dana).
student(timur).

course(programming_1).
course(programming_2).
course(data_structures).
course(databases).
course(artificial_intelligence).
course(machine_learning).

% completed(Student, Course)
completed(aida, programming_1).
completed(aida, programming_2).
completed(aida, data_structures).
completed(aida, databases).
completed(miras, programming_1).
completed(miras, databases).
completed(dana, programming_1).
completed(dana, programming_2).
completed(dana, data_structures).
completed(timur, programming_1).

% requires(Course, Prerequisite)
requires(programming_2, programming_1).
requires(data_structures, programming_2).
requires(artificial_intelligence, data_structures).
requires(artificial_intelligence, databases).
requires(machine_learning, artificial_intelligence).

% ------------------------------------------------------------
% Задание 1. Факты и простые запросы
% ------------------------------------------------------------

student(aliya).
completed(aliya, programming_1).
completed(aliya, programming_2).

% Контрольные запросы:
% ?- completed(aliya, programming_1).   -> true.
% ?- completed(aliya, databases).        -> false.

% ------------------------------------------------------------
% Задание 2. Правила и составные цели
% ------------------------------------------------------------

ai_candidate(Student) :-
    completed(Student, data_structures),
    completed(Student, databases).

strong_student(Student) :-
    completed(Student, programming_2),
    completed(Student, data_structures).

% Запрос: ?- strong_student(Student).

% ------------------------------------------------------------
% Задание 3. Унификация (проверяется в консоли SWI-Prolog)
% ------------------------------------------------------------
% ?- record(Name, Course) = record(aida, databases).
% ?- pair(X, X) = pair(aida, miras).
% ?- [Head | Tail] = [programming_1, databases, ai].

% ------------------------------------------------------------
% Задание 4. Проверка непосредственного допуска
% ------------------------------------------------------------

missing_direct(Student, Course, Prerequisite) :-
    student(Student),
    requires(Course, Prerequisite),
    \+ completed(Student, Prerequisite).

immediate_eligible(Student, Course) :-
    student(Student),
    course(Course),
    \+ missing_direct(Student, Course, _).

% Запросы:
% ?- missing_direct(miras, artificial_intelligence, What).
% ?- immediate_eligible(aida, artificial_intelligence).
% ?- immediate_eligible(miras, artificial_intelligence).
% ?- immediate_eligible(dana, artificial_intelligence).

% ------------------------------------------------------------
% Задание 5. Транзитивные пререквизиты
% ------------------------------------------------------------

prerequisite(Course, Prerequisite) :-
    requires(Course, Prerequisite).

prerequisite(Course, Prerequisite) :-
    requires(Course, Intermediate),
    prerequisite(Intermediate, Prerequisite).

% Запросы:
% ?- prerequisite(artificial_intelligence, programming_1).
% ?- prerequisite(machine_learning, Course).

% ------------------------------------------------------------
% Задание 6. Полный допуск и список недостающих курсов
% ------------------------------------------------------------

missing_all(Student, Course, Missing) :-
    setof(P,
          (prerequisite(Course, P), \+ completed(Student, P)),
          Missing), !.
missing_all(_, _, []).

eligible(Student, Course) :-
    student(Student),
    course(Course),
    missing_all(Student, Course, []).

% Запросы:
% ?- missing_all(miras, artificial_intelligence, Missing).
% ?- eligible(aida, artificial_intelligence).
% ?- eligible(miras, artificial_intelligence).
% ?- eligible(dana, artificial_intelligence).

% ------------------------------------------------------------
% Задание 7. Безопасность рекурсии
% ------------------------------------------------------------

safe_prerequisite(Course, Prerequisite) :-
    safe_prerequisite(Course, Prerequisite, [Course]).

safe_prerequisite(Course, Prerequisite, _) :-
    requires(Course, Prerequisite).

safe_prerequisite(Course, Prerequisite, Visited) :-
    requires(Course, Next),
    \+ memberchk(Next, Visited),
    safe_prerequisite(Next, Prerequisite, [Next | Visited]).

% Временный тест цикла (раскомментировать при проверке и убрать):
% :- assertz(requires(programming_1, machine_learning)).
% Запрос: ?- setof(P, safe_prerequisite(machine_learning, P), Ps).
% Удаление цикла: ?- retract(requires(programming_1, machine_learning)).

% ------------------------------------------------------------
% Задание 8. Интегрированный отчёт
% ------------------------------------------------------------

recommendation(Student, Course, eligible, []) :-
    eligible(Student, Course).

recommendation(Student, Course, missing, Missing) :-
    missing_all(Student, Course, Missing),
    Missing \= [].

% Запросы:
% ?- recommendation(miras, artificial_intelligence, Status, Missing).
% ?- student(S), recommendation(S, artificial_intelligence, Status, Missing).
% ?- student(S), recommendation(S, machine_learning, Status, Missing).
