> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Sorting Algorithms Visualized"
tags: [source/youtube, lesson/video, deep-dive]
original_title: "It Looks Chaotic… But It Isn’t (Sorting Algorithms) | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=pMWQGCXyPrg
date: 2026-02-01
duration: "26:40"
duration_seconds: 1600
video_id: "pMWQGCXyPrg"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "implements and visualizes bubble, insertion, merge, quick and heap sort on part bars in Studio, with time complexity and when to use each"
---

# Sorting Algorithms Visualized

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=pMWQGCXyPrg) · 2026-02-01 · 26:40

![[stewiepfing-pMWQGCXyPrg-01.jpg|320]]

## Summary

Five sorting algorithms implemented in Luau and animated on rows of part bars so you can watch them work. Bubble sort swaps neighbours repeatedly (O(n²), simplest and slowest). Insertion sort grows a sorted prefix and is fast on nearly sorted lists. Merge sort splits in halves and merges (O(n log n), stable, extra memory). Quick sort partitions around a pivot (fastest on average, O(n²) worst case with bad pivots). Heap sort builds a max-heap and pulls the top repeatedly (O(n log n), in place, not stable).

## Key steps

1. Make N bars with heights from a shuffled array and keep an array of the parts in the same order.
2. Implement each algorithm against the array and call a `swap(i, j)` or `set(i, value)` helper that also updates the bar sizes and positions.
3. Yield with `task.wait()` inside the helper so the sort animates instead of finishing in one frame.
4. Compare step counts across algorithms with the same input.
5. In real code use `table.sort(t, comparator)`, and only hand-roll a sort for stability or custom data structures.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `table.sort`
- `table.clone`
- `task.wait`
- `BasePart.Size / Position`
- `Random:Shuffle`

## Gotchas

- `table.sort` isn't stable, so equal elements can reorder. Add a tiebreaker such as an id to the comparator.
- A `table.sort` comparator must be a strict weak ordering (`a < b`, never `<=`) or it can error with 'invalid order function'.
- Recursive merge and quick sorts on huge arrays can be slow in Luau. Prefer `table.sort` for performance.

## Example (original Luau, not the creator's code)

```lua
-- Stable leaderboard sort: by score descending, then by userId for ties
type Entry = { userId: number, score: number }

local function sortLeaderboard(entries: { Entry })
	table.sort(entries, function(a, b)
		if a.score ~= b.score then
			return a.score > b.score
		end
		return a.userId < b.userId -- tiebreaker keeps order deterministic
	end)
end

-- Insertion sort: great when the list is already almost sorted (e.g. after one score change)
local function insertionSort(list: { number })
	for i = 2, #list do
		local value, j = list[i], i - 1
		while j >= 1 and list[j] > value do
			list[j + 1] = list[j]
			j -= 1
		end
		list[j + 1] = value
	end
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=0s) Intro
- [0:26](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=26s) Bubble Sort
- [6:18](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=378s) Insertion Sort
- [10:38](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=638s) Merge Sort
- [16:34](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=994s) Quick Sort
- [20:08](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=1208s) Heap Sort
- [26:24](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=1584s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:34](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=34s)**

![[stewiepfing-pMWQGCXyPrg-01.jpg]]

**[6:26](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=386s)**

![[stewiepfing-pMWQGCXyPrg-02.jpg]]

**[10:46](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=646s)**

![[stewiepfing-pMWQGCXyPrg-03.jpg]]

**[16:42](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=1002s)**

![[stewiepfing-pMWQGCXyPrg-04.jpg]]

**[20:16](https://www.youtube.com/watch?v=pMWQGCXyPrg&t=1216s)**

![[stewiepfing-pMWQGCXyPrg-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - The Entire math Library]]
- [[YouTube - stewiepfing - Luau Patterns and Tricks - Variadics, Early Returns and Short Circuits]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Performance

**In the vault:**

- Luau table Library
- Guide - Leaderstats and Leaderboards

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Some sorting algorithms are fast, some are slow, and some you should never use. So, in today's video, we're going over five of the most notable sorting algorithms and visualizing them inside Roblox Studio so you can actually see how they work. And if this helps you understand sorting a little bit better, please consider leaving a like and subscribe. I greatly appreciate it and it means a lot. But let's jump into the first one.
>
> **[0:26] Bubble Sort**
>
> `[0:26]` So, first off, we have Bubbles. And bubble sort is the most simple and also the most painful sorting algorithm because basically it works by repeatedly comparing two neighboring values and swapping them if they're out of [music] order. And so bigger values slowly bubble to the end one step at a time. It's very easy to understand, but it's also extremely inefficient for large lists. And so the takeaway for bubble sort is that it's good to dive into sorting and learn more about it, but it's bad for performance and rarely used in practice nowadays. And so here is our example of bubble sort in Roblox Studio. So let's go ahead and organize these bars we have here from shortest to [music] the tallest. And let's do it through bubble source. So let's go ahead and start it. And as you can see here, it's comparing every [music] two until it finds the tallest one. So there, that one is locked in place. That is the tallest bar. And it
>
> `[1:27]` keeps going through the entire thing until it sorts everything in the correct height. So I'm just going to go ahead and let this keep running. [music] And it'll take a while, but here we go. All right, so it's finally done. We [music] used bubble sort to sort all of the heights of the bars. Again, not the most efficient and it only compares two bars at one time, but there you have it. All right, so now let's get into the actual code for this bubble sort script and how it actually works. So to start off, we have some bar settings, which is the amount of bars we will have, the width for a bar, the spacing between them, and then the max height a bar can have. And so then we have this bars table which we store all of them in. And so then we have this for loop which runs for the amount of bars that we have. So right now it would be 25. [music]
>
> `[2:29]` So we basically create 25 parts. So we create a new bar part. Set the anchor property to true. Set the size to the bar width and also with a random height between five and the max height. We then set the position for the bar depending on what number it is. We set the color to white. Set the parent and then store that bar inside of the table. And then down here we just have a simple highlight helper function which just sets the bar's color. And so then we can just easily see for whatever bar we are sending in what color we want. So [music] we have that and then we have the swap function which swaps positions of two bars in an array and also physically. So we have two positions here I and J [music] and we get two bars at those positions in the array and we highlight those two bars yellow to indicate that we are selecting them. And then this is the most important part and
>
> `[3:32]` that is actually swapping the positions in the array. So here we're just swapping the INJ positions for those parts in the array. And then we tween the physical bars to swap positions. So bar A would go to the position that [music] B is in and B would go to the old position that bar A was in. And then we play both twins. We wait for tween A to complete. Then after the tween has completed, then we highlight or color the parts [music] back to white indicating that they are done swapping. And so now let's get into the actual bubble sort logic and [music] function for this script. So here we have an outer loop which is a for loop. And this will run the for the amount of bars we have. So again it'll be 25. [music] And in this loop, after each pass, it pushes the largest bar [music] to the end, which was we seen in the example or the visual I just showed you. And so that
>
> `[4:33]` means that after each pass, [music] one more bar is guaranteed to be sorted. And so then this swapped variable here is an early exit optimization. And so basically it means that if nothing swaps, then the array is already sorted. And then we have this inner for loop here which we are saying for J is equal to 1 comma the amount of bars minus I. And the reason why we say [music] minus I is because we want to skip the bars that are already sorted. So we subtract them from the number of bars. So if they're already sorted then we don't need to loop through them and touch again touch them [music] again. So we won't. And so then we get our two bars that are being compared and we color them blue. And then we check that if the left bar is taller than the right one, then we're going to swap them. So we call swap and send in the data and the positions. And then we set swapped equal to true. And so then if the left bar is
>
> `[5:36]` not taller than the right one, then we just highlight them white. And pretty much nothing happens. And then down here is where we mark the sorted bars. So this just makes it so that the bar that is sorted, we color it green. And then if we go through a full pass without swapping, then we are done and we break out of the loop. And then finally, just to guarantee everything's green. I'm don't think I really need this here, but I just loop through all the bars and make them all green. [music] And then you can ignore what's down here because this is just how I activated it for the video. So there it is. This is the full bubble sort script. [music]
>
> **[6:18] Insertion Sort**
>
> `[6:18]` The next sorting algorithm we're going to cover is insertion sort. [music] And insertion sort is where you take one value at a time and insert it into its correct position in the already sorted section. It's much faster than bubble sort for small or nearly sorted lists, but it's still quite slow at scale. [music] And so the takeaway here for insertion sort is that it shines when the data is already mostly sorted. And so again here we have our bars. And if [music] I activate it, you will notice that it takes a bar and compares [music] it with the already sorted bars and then finds its position in the already sorted bars. does take a little bit, but there we go. There is all of our sorted bars. And so here is our insertion sort code.
>
> `[7:21]` It's pretty much almost the exact same thing as bubble sort. It's just we have a move bar function which just takes the bar and then the new x position. So just a new helper function and then obviously the new insertion sort function. So we are just going to mainly cover [music] what's going on here. And so as I just mentioned, insertion sort builds a sorted section on the left and each step it takes one bar and inserts it into the correct position. And so here we have a for loop which starts at the index of two. And [music] we do this because the first bar is already considered sorted. So that is why we start at number two and not one. And so then we get a key bar which is the one we are trying to insert. So we can think of it think of it as it's temporarily picked up. And so we this is the bar that we are going to insert into the sorted section on the left. And to indicate that this is the key we make
>
> `[8:23]` that yellow. And then we have this J variable which is I minus one meaning it basically [music] walks I guess you could call it or moves left. And so this basically just goes through the already sorted section. And then we have this while loop which says that while the bar to the left is bigger than the key, then we're going to basically keep shifting it right. And so we're going to go through every bar and look at their height. So if the bar is too big, then we're going to highlight it red and keep it moving. And then down here is where we actually shift the bar right. And so this is a very important part of the code because it's not swapping it. [music] It's just copying the bar one position to the right. So J + one. And then we do the same thing for the physical bar which you can see here. And then multiply it by the spacing. And then we also highlight that same bar with green. Or actually I don't think
>
> `[9:24]` it's the same bar. It's just marking the shifted bar as sorted. And then we subtract one from J to keep moving left and to keep checking. [music] And then down here is where we set the position of the key bar to basically move it into its new position. And here we set it in the array and also move it physically. And then highlight the key green to indicate that it is in the correct place and we don't need to move it anymore. And so then now when we're outside of the loop, the sorted section will basically keep growing as the insertion keeps going on. And then once again here we loop through all the bars and highlight them green. So to once again show off the example, I'm going to start it here. It keeps building the sorted section and the red bars are just uh the [music] indicating that it's moving through the bars because it's not in the correct position. And it keeps moving through
>
> `[10:24]` the sorted list until it finds its correct place. And it keeps doing that until all the bars are sorted like so. [music]
>
> **[10:38] Merge Sort**
>
> `[10:38]` All right. So now we have merge sort. And the main thing you need to know about merge sort is that it sorts the data using a divide and conquer approach. So the list gets split in half over and over until everything is separated and then it's merged back together in the correct order and generally it's fast and consistent but uses extra memory. So the takeaway for merge sort is that it trades memory for reliable speed. And so here once again is our merge sort example. So let me go ahead and start it. And [music] you will start to notice that everything starts getting split in half and then getting in getting sorted in the correct order. So here we have one side that is complete and then it divides up this other side and does the same [music] thing. And then eventually everything is
>
> `[11:39]` correctly sorted just like that. And to get into how this actually works again same baseline code here with the same functions but here we have merge and then merge sort. Now to start off with merge sort this is basically the recursive function that helps this keep going. So first we check if left is less than right. This is checking that if this section has more than one element then it can still be split. And so once again as I just said it keeps splitting up. So if there's nothing to split up then it's not going to work. But as long as there is still something to split then we're good. So we come down here to this mid variable. This finds the middle index. And we're going to use this to split the range into [music] the left half, which is from left to the middle,
>
> `[12:39]` and [music] then middle plus one, which is from the right uh right side on the right half. And so here is where the recursion comes into play. It keeps splitting up the sides, the halves, and it keeps doing that until each section has one bar. And it's only after both halves are sorted do we then merge them in this function. Which then to get into more how this works. This for loop here for i is equal to left, [music] right. This is just marking the bars as part of the current merge. So we're just going to mark them yellow. And then we have an a left array and a right array. So we copy both of the halves into temporary arrays. So then we can compare them easily and safely. And so then after we insert everything then we have the left array that is sorted and the right array that is sorted. And then we have these three variables here which is I. These
>
> `[13:41]` or I, J and K. I is a pointer to the left array. J is a pointer to the right array [music] and then K is the main array position. And then finally, you will notice that we have three while loops here. And it gets a little bit more complex. So I'm going to explain it in a way which will help you guys understand it best. So imagine you have two stacks of sorted cards. And the left stack is 379 and the right stack is 1 and four. And let's say you're building a new sorted stack by comparing the top cards. And [music] so to put in perspective what this first loop is doing, this first loop runs as long as both stacks still have cards. And [music] so if both stacks still have cards, then we are going to compare the top card from each stack and pick the smaller one. So for example, in our example with our left and right stacks,
>
> `[14:42]` we're going to compare three and one. So, it'll pick one because it's a smaller one. [music] It's going to compare three and four. It's going to pick three. And going to compare seven and four. And it's going to pick four. And so now after that, the right stack is empty. So then the loot stops. And so at this point, our sorted result is 1 3 and four. But we still have seven and nine in the left stack. So, what these two loops down here are doing is this first loop here, loop two, this is the left stack cleanup, where if there's any cards left in the left stack, then we're just going to dump them on top. And we can do that because we know they're already sorted and they're bigger than everything we've already placed. So, we would put seven and nine there. And then this loop, this third loop down here basically does the same thing but just for the right stack. And only one of
>
> `[15:44]` these cleanup loops will run. And it will run for whichever stack still has cards left. So to rephrase what I just said, this first loop compares and picks a smaller number until one stack is empty. This second loop is a basically a cleanup for the left stack if there are any leftover cards [music] in our case. And then again another cleanup for the right stack if there's any [music] cards. And I don't quite remember why I have this here. It's highlighting all the bars as white, which I don't believe I need anymore. So I think I can get rid of that because down here we're marking them all as green anyways when they are all good to go. But once again, here is our merge sort script.
>
> **[16:34] Quick Sort**
>
> `[16:34]` All right, so the fourth sorting algorithm we have is quick sort and it's usually the fastest in practice, but there's a little bit of a catch with it. So it picks a pivot value and then moves everything smaller to one side and everything larger to the other side. And then it repeats that process recursively. And so when the pivot choice is good, it's insanely fast. But when [music] the pivot choice is bad, then things slow down. So basically, in a nutshell, quicksort lives and dies by its pivot in a lot of cases. And so once again, our example in Roblox Studio here, if we start it, you can see that our pivot is marked as red and then it sorts everything left of that pivot, as you can see here. And it keeps doing that until everything is sorted. And as you can see, it's very fast. And then everything is already sorted. And for quick sort, we have two
>
> `[17:35]` functions that come with it, which is partition and then quick sort. So [music] this partition function is the heart of the entire thing because it chooses a pivot and it rearranges the array around it and then returns the pivot's final position. So here is where we get the pivot [music] and also color it red like I mentioned. And then we have this I variable which is a pointer. It basically just tracks the boundary of the values smaller than the pivot. And so then we scan the array from left to right and compares this loop compares each bar to the pivot. So and we also mark the bar that we're comparing to the pivot in blue. And [music] so if the current bar is smaller than the pivot then it belongs to the left. So then I moves right and we swap and we swap the position so that the smaller value is in the correct zone. And then down here we are swapping the
>
> `[18:39]` pivot position. So it puts the pivot between the smaller and larger values and locks it into its final place and [music] marked it as white. And then we are returning the pivots's index because the pivot is in its correct position and we won't need to come back to that same place. So again to summarize this partition function, it rearranges the array so that everything smaller is on the left and the pivot is in the middle and everything bigger is on the right. And so now we can get into the quick sort function which is where the recursive divide and sort of conquer happens. So here we're checking if low is less than high. So if there's more than one bar in this section then we're going to keep sorting and then we get a pi variable from partition which is pivot index. And so here that's again where we partition the array. And so then [music] the pivot is now fixed in
>
> `[19:39]` its position. And then we get the left side of the pivot and the right side of the pivot and recursively quick sort the left and right sides. But again, we don't touch the pivot. So that is why for the left side, we subtract one from the pivot index and add one to the pivot index to avoid the index where the pivot is at. [music] And that is basically how everything here works.
>
> **[20:08] Heap Sort**
>
> `[20:09]` Now the last sorting algorithm we are going to be going over is heap sort which is a little special because it turns your data into a special tree structure or it turns it into what is known as a heap which is a data structure where each node is greater than its children and then it repeatedly removes the largest node from that heap and places it at the end of the array which [music] is similar to selection. ction sort in that manner and selection sort I actually did not cover in this video but in a bit I will cover some more algorithms that if you guys are interested in can look those up but again selection sort I did not cover in this video and so here if I play my example of heaps sort you can see that there is a lot of colors and a lot of things happening with heapsort and it all doesn't make a whole lot of sense right now, but it
>
> `[21:10]` will here soon when I explain more into what this does here. I'll just let it play. All right, so here is our two functions for [music] heapsort. We have heapsort and then we have heapify. And so this works [music] in two phases like you can see. And as I mentioned, [music] we what we need to first understand in more depth is what a heap is. So it is like a family tree where every parent is bigger than the children. And so to help visualize this and help understand this better, let's say we had in an array with 10 5 and [music] 4. And we want to represent a tree out of this. So for any position or any index at I, the left child is at position 2 * I and the right child is at position 2 * I + 1. So then your tree
>
> `[22:15]` would look a little something like this where 10 is at the top and then we have five and three and then we have two and four. So 10 would be at position one, five and three would be at positions 2 and three. And then two and four would be at positions four and five. And what this heapy function does is it makes sure that a parent is bigger than its children. And if it's not, we swap them and keep going down. And so let's say in the heap we are [music] at position two, which has a value of five. And so then we have five bars total. >> [music] >> So first we need to find the largest. So the parent is at position two which has a value of five. Then we have the left child which is at position four which is the value of two. And then the right child which has a position of five and is the value of four. We're going to compare those three. And the parent which has a value of five is already the
>
> `[23:16]` largest. So we are good there. But let's say it wasn't. Let's say position two had a value of one. So then the parent is one, left is two and right is [music] four. Four is the largest. So then we need to swap four with one. And so then we call heapify again on where the one ended up which is now at position five to make sure that it's in the right place too. And so that is where the recursive call and recursion comes into play. And we can see that in our code too where we have heapify here with n and largest. This just makes it so it keeps fixing down the tree. So that is what the heapy function does. Now let's get into heap sort. So here in this for loop we start from the middle and work backwards calling heapify on every parent node. And why we do it from the
>
> `[24:18]` middle is because the second half are all what you would call children or leaf nodes. And so they are already valid. And so after this, the biggest value is guaranteed to be at position one or the root. And then we move into this next phase, this for loop here, where we move the biggest to the end. We mark it as sorted. And then [music] we fix the heap so that it is smaller. And so if you're following along with this whole thing, basically the biggest value is at position one, which is [music] the root. And we swap it with the last unsorted position or basically move it to the end. [music] And then we mark it green. So then it's in its final sorted spot. And then we heapify the route again. But we ignore the sorted part. [music] And we keep repeating that to then have our final sorted result. And so now I want to
>
> `[25:18]` cover more on what the colors actually mean for [music] each of these bars. So if I go ahead and run this again and test it, as you can see, there are quite a few colors. We have red, green, yellow, and blue. So what do each of these colors mean? So red, red is the parent that is being checked and it's the node that we are currently heapifying. So we're checking if it's bigger than its children. And then when you see blue or the cyan, this is the those are the children that are being compared to the parents. And you see the yellow that is the bars that are being swapped with each other. So when we find a child that is bigger than the parent then we highlight both of them uh before swapping them and then finally then you can see the green green means that the bar is in its final sorted position and everything is sorted and we don't need to touch that bar. So here again is heap sort and now everything is sorted.
>
> **[26:24] Outro**
>
> `[26:24]` So yeah guys this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I'll see you guys in the next video [music] and peace.
