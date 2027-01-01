/*
 Fruit Into Baskets (LeetCode #904)(Equivalently: Longest Subarray with At Most 2 Distinct Elements) 
 Prompt: You are given an integer array fruits where fruits[i] is the type of fruit the \[i^{th}\]⁠
 tree produces. You have two baskets, and each basket can only hold a single type of fruit (unlimited quantity).
 Starting from any tree of your choice, you must pick one fruit from every tree moving to the right until you hit a tree that doesn't fit in your baskets. 
 Return the maximum number of fruits you can pick.
 Example 1: fruits = [1, 2, 1] → 3 ([1, 2, 1])
 Example 2: fruits = [0, 1, 2, 2] → 3 ([1, 2, 2])
 Example 3: fruits = [1, 2, 3, 2, 2] → 4 ([2, 3, 2, 2]) 
*/
import java.util.*;

class FruitIntoBasket
{
	
	public static int maximumFruits(int[] fruit)
	{
		if(fruit.length<=2)
		{
			return fruit.length;
		}
		int left = 0;
		int right = 1;
		int len = 0;
		Map<Integer,Integer> map = new HashMap<>();
		map.put(fruit[0],0);
		
		
		while (right < fruit.length)
		{
				if (!map.containsKey(fruit[right]) && map.size() == 2)
				{
					int pos = Collections.min(map.values());
					int remEle = fruit[pos];
					left = pos + 1;
					map.remove(remEle);
					map.put(fruit[right], right);
				}
				else if (map.containsKey(fruit[right]))
				{
					map.replace(fruit[right], right);
				}
				else
				{
					map.put(fruit[right], right);
				}
				right++;
				len = Math.max(len, right - left);
		}
		
		return len;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt();
		int[] fruit = new int[noe];
		
		for(int index = 0; index < noe; index++)
		{
			fruit[index] = sc.nextInt();
		}
		
		System.out.println("Maximum Fruits: "+maximumFruits(fruit));
	}
}