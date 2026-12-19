class TrieNode:
	def __init__(self):
		self.isterminal = False
		self.children = {}

	
class Trie:
	def __init__(self):
		self.root = TrieNode()
		
	def add_word(self, word)->None:
		node = self.root
		for c in word:
			if c not in node.children:
				node.children[c] = TrieNode()
			node = node.children[c]
		node.isterminal = True

	def find_word(self, word)->bool:
		node = self.root
		for c in word:
			if c not in node.children:
				return False
		return True if node.isterminal else False

	def find_prefix(self, word)->bool:
		node = self.root
		for c in word:
			if c not in node.children:
				return False
		return True












if __name__=="__main__":
	word_tree = Trie()
	word_tree.add_word('apple')
	word_tree.add_word('ape')
	word_tree.add_word('orango')

	word_tree.find_word('apple')

	word_tree.find_prefix('appe')


		
