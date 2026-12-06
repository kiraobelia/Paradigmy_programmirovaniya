% ============================================================
% Индивидуальный вариант 1: Стипендия (eligible_for_grant/1)
% Файл: variant_task.pl (кодировка UTF-8)
% ============================================================

% Факты (14 фактов)
student(aida).
student(miras).
student(dana).
student(timur).
student(aliya).

gpa(aida, 4.8).
gpa(miras, 3.6).
gpa(dana, 4.2).
gpa(timur, 4.5).
gpa(aliya, 4.9).

has_debt(miras).
has_debt(timur).

mentor(aida, dana).
mentor(aliya, aida).

% Правила (5 правил)

% Рекурсивная цепочка наставничества
mentored_by(Junior, Senior) :-
    mentor(Senior, Junior).

mentored_by(Junior, Senior) :-
    mentor(Mid, Junior),
    mentored_by(Mid, Senior).

% Отсутствие задолженности
no_debts(Student) :-
    student(Student),
    \+ has_debt(Student).

% Повышенная стипендия (составная цель: балл >= 4.7 и нет долгов)
high_grant(Student) :-
    gpa(Student, Gpa),
    Gpa >= 4.7,
    no_debts(Student).

% Обычная стипендия (составная цель: балл >= 4.0 и нет долгов)
regular_grant(Student) :-
    gpa(Student, Gpa),
    Gpa >= 4.0,
    no_debts(Student).

% Основной предикат варианта
eligible_for_grant(Student) :-
    high_grant(Student).

eligible_for_grant(Student) :-
    regular_grant(Student),
    \+ high_grant(Student).

% Демонстрационные запросы:
% ?- eligible_for_grant(dana).        -> true.
% ?- high_grant(aida).              -> true.
% ?- eligible_for_grant(miras).       -> false.
% ?- eligible_for_grant(timur).       -> false.
% ?- eligible_for_grant(S).           -> S = aida ; S = aliya ; S = dana.
% ?- mentored_by(dana, Who).          -> Who = aida ; Who = aliya.
