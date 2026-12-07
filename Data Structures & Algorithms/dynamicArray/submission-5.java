class DynamicArray {

    
    int capacity;
    int size;
    ArrayList<Integer> array;

    public DynamicArray(int capacity) {
        this.capacity = capacity;
        this.array = new ArrayList<Integer>();
        this.size = 0;
    }

    public int get(int i) {
        return this.array.get(i);
    }

    public void set(int i, int n) {
        this.array.set(i, n);
    }

    public void pushback(int n) {
       if (this.size == this.capacity) {
            this.resize();
        }
        this.array.add(n);
        this.size++;
    }

    public int popback() {
        this.size--;
        Integer temp =this.array.get(this.size);
        this.array.remove(this.size);
        return temp;
    }

    private void resize() {
        this.capacity *= 2;
    }

    public int getSize() {
        return this.size;
    }

    public int getCapacity() {
        return this.capacity;
    }
}
