import heapq
import pytest
# Incomplete
class Twitter:

    def __init__(self):
        self.tweetMap = {} # map: key userId, max pq containing tweetIds for that user
        self.followerMap = {} # map: userId(followee) -> set([followers' user Ids])

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweetMap:
            self.tweetMap[userId] = []
        tweetPq = self.tweetMap[userId]
        heapq.heappush_max(tweetPq, tweetId)
        return None

    def getNewsFeed(self, userId: int) -> list[int]:
        relevantTweetIds = []
        if userId in self.tweetMap and userId in self.followerMap:
            followers = self.followerMap[userId]

            i = 0
            while i < 10:
                latestTweetFromAllFollowers = -1
                for followerId in followers:
                    tweetsForFollowerId = self.tweetMap[followerId]
                    if tweetsForFollowerId:
                        latestTweetFromFollowerId = tweetsForFollowerId[0]
                        latestTweetFromAllFollowers = max(latestTweetFromAllFollowers, latestTweetFromFollowerId)
                heapq.heappush_max(relevantTweetIds, latestTweetFromAllFollowers)
                i += 1

        return relevantTweetIds

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.followerMap:
            self.followerMap[followeeId] = set()
        self.followerMap[followeeId].add(followerId)
        return None

    def unfollow(self, followerId: int, followeeId: int) -> None:
        try:
            if followeeId in self.followerMap:
                self.followerMap[followeeId].remove(followerId)
        except KeyError:
            return None
        return None


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)

def runTest(actions, inputs):
    t = Twitter()
    outputs = [None]

    for i in range(1, len(actions)):
        ac = actions[i]
        inp = inputs[i]
        print(f"----- i={i}, action: {ac},\tinput: {inp}")
        match ac:
            case "postTweet":
                t.postTweet(inp[0], inp[1])
                outputs.append(None)
            case "getNewsFeed":
                r = t.getNewsFeed(inp[0])
                outputs.append(r)
            case "follow":
                r = t.follow(inp[0], inp[1])
                outputs.append(None)
            case "unfollow":
                t.follow(inp[0], inp[1])
                outputs.append(None)
        
        print(f"{t.tweetMap=}")
        print(f"{t.followerMap=}")
        print("outputs so far: ", outputs)
    return outputs


def test1():
    actions = ["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"]
    inputs = [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]
    outputs = runTest(actions, inputs)
    print("outputs:", outputs)
    expected = [None, None, [5], None, None, [6, 5], None, [5]]
    print("expected:", expected)
    assert outputs == expected

if __name__ == "__main__":
    test1()
