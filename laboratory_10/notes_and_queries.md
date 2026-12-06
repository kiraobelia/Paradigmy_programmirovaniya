# Запросы, объяснения и контрольные вопросы

## Загрузка файлов в SWI-Prolog
?- [knowledge_base].
?- [variant_task].

## Контрольные запросы и ответы
- completed(aliya, programming_1). -> true.
- completed(aliya, databases). -> false.
- strong_student(Student). -> Student = aida ; Student = dana.
- record(Name, Course) = record(aida, databases). -> Name = aida, Course = databases.
- pair(X, X) = pair(aida, miras). -> false.
- [Head | Tail] = [programming_1, databases, ai]. -> Head = programming_1, Tail = [databases, ai].
- missing_direct(miras, artificial_intelligence, What). -> What = data_structures.
- immediate_eligible(aida, artificial_intelligence). -> true.
- prerequisite(artificial_intelligence, programming_1). -> true.
- missing_all(miras, artificial_intelligence, Missing). -> Missing = [data_structures, programming_2].
- eligible(aida, artificial_intelligence). -> true.
- recommendation(miras, artificial_intelligence, Status, Missing). -> Status = missing, Missing = [data_structures, programming_2].

## Цепочка логического вывода: prerequisite(artificial_intelligence, programming_1).
1. Вызывается prerequisite(artificial_intelligence, programming_1), ищется Intermediate через requires(artificial_intelligence, Intermediate).
2. Подставляется Intermediate = data_structures, вызывается prerequisite(data_structures, programming_1).
3. Подставляется Intermediate = programming_2, вызывается prerequisite(programming_2, programming_1).
4. Срабатывает базовый случай requires(programming_2, programming_1) -> true..

## Непосредственные и транзитивные пререквизиты, безопасность рекурсии
- immediate_eligible/2 проверяет только прямые связи requires/2, а eligible/2 через prerequisite/2 и missing_all/3 учитывает всю цепочку зависимостей.
- safe_prerequisite/3 ведёт список Visited и проверяет \+ memberchk(Next, Visited), защищая от зацикливания при циклах в requires/2.
- Декларативный подход отделяет описание фактов и правил от алгоритма поиска решений с возвратом (;).

## Ответы на контрольные вопросы
1. Факт — безусловное утверждение; правило (Голова :- Тело.) выводит цель из условий; запрос (?- ...) проверяет истинность или подбирает значения переменных.
2. Унификация сопоставляет термы и связывает переменные; в pair(X, X) = pair(aida, miras) переменная X не может одновременно равняться двум разным атомам, поэтому результат false..
3. Точка выбора — место с несколькими вариантами доказательства; следующее решение запрашивается нажатием ;.
4. Базовый случай останавливает рекурсию; без него, уменьшения задачи или контроля циклов возникает бесконечный поиск.
5. Непосредственные пререквизиты — прямые требования (requires/2), транзитивные — все прямые и косвенные по цепочке (prerequisite/2).
