-- Return users who have liked every post authored by Harry.
SELECT u.username FROM users AS u
-- For the candidate user, ensure no Harry post is left unliked.
WHERE NOT EXISTS (SELECT 1 FROM posts AS p JOIN users AS h ON h.user_id = p.user_id
                  WHERE h.username = 'Harry' AND NOT EXISTS
                    (SELECT 1 FROM likes AS l WHERE l.user_id = u.user_id AND l.post_id = p.post_id))
-- Guard against the case where Harry has no posts, which would make the above predicate vacuously true.
AND EXISTS (SELECT 1 FROM posts AS p JOIN users AS h ON h.user_id = p.user_id WHERE h.username = 'Harry')
-- Order by the user's primary key to match the required output order.
ORDER BY u.user_id;
