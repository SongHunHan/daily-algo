def solution(id_list, report, k):
    reporters = {user: set() for user in id_list}

    for record in report:
        reporter, reported = record.split()
        reporters[reported].add(reporter)

    mail_counts = {user: 0 for user in id_list}

    for users in reporters.values():
        if len(users) >= k:
            for user in users:
                mail_counts[user] += 1

    return [mail_counts[user] for user in id_list]
