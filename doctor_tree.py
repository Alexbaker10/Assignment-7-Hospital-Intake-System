class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, new_doctor, side):
        new_node = DoctorNode(new_doctor)
        if not self.root:
            self.root = new_node
            return

        parent_node = self._find_node(self.root, parent_name)

        if not parent_node:
            raise ValueError(f"Parent node '{parent_name}' not found in the tree.")

        if side == "left":
            if parent_node.left:
                raise ValueError(f"Left side of '{parent_name}' is already occupied.")
            parent_node.left = new_node
        elif side == "right":
            if parent_node.right:
                raise ValueError(f"Right side of '{parent_name}' is already occupied.")
            parent_node.right = new_node
        else:
            raise ValueError(f"Invalid side '{side}'. Must be 'left' or 'right'.")

    def _find_node(self, node, name):
        if node is None:
            return None
        if node.name == name:
            return node
        left_result = self._find_node(node.left, name)
        if left_result:
            return left_result
        return self._find_node(node.right, name)

    def preorder(self, node):
        result = []
        if node:
            result.append(node.name)
            result.extend(self.preorder(node.left))
            result.extend(self.preorder(node.right))
        return result

    def inorder(self, node):
        result = []
        if node:
            result.extend(self.inorder(node.left))
            result.append(node.name)
            result.extend(self.inorder(node.right))
        return result

    def postorder(self, node):
        result = []
        if node:
            result.extend(self.postorder(node.left))
            result.extend(self.postorder(node.right))
            result.append(node.name)
        return result

if __name__ == "__main__":
    tree = DoctorTree()
    tree.insert(None, "Dr. Hobbs", None)
    
    try:
        tree.insert("Dr. Hobbs", "Dr. Wonder", "right")
        tree.insert("Dr. Hobbs", "Dr. Chase", "left")
        tree.insert("Dr. Chase", "Dr. Strange", "left")
        tree.insert("Dr. Chase", "Dr. Who", "right")
        
        print("Preorder Traversal:", tree.preorder(tree.root))
        print("Inorder Traversal:", tree.inorder(tree.root))
        print("Postorder Traversal:", tree.postorder(tree.root))

        print("\nTesting edge cases:")
        try:
            tree.insert("Dr. Hobbs", "Dr. Doom", "left")
        except ValueError as e:
            print(e)
            
        try:
            tree.insert("Dr. Hobbs", "Dr. Manhattan", "inbetween")
        except ValueError as e:
            print(e)

    except Exception as e:
        print("An error occurred:", e)