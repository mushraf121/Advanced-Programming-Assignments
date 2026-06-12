import React, { useRef, useState } from 'react';
import {
StyleSheet,
Text,
TouchableOpacity,
View,
} from 'react-native';

export default function Index() {
const [count, setCount] = useState(0);
const [isDarkMode, setIsDarkMode] = useState(false);
const intervalRef = useRef<any>(null);

const handleIncrement = () => {
setCount(count + 1);
};

const handleDecrement = () => {
if (count > 0) {
setCount(count - 1);
}
};

const handleReset = () => {
setCount(0);
};

const toggleTheme = () => {
setIsDarkMode(!isDarkMode);
};
const startIncrement = () => {
intervalRef.current = setInterval(() => {
setCount((prev) => prev + 1);
}, 100);
};

const startDecrement = () => {
intervalRef.current = setInterval(() => {
setCount((prev) => (prev > 0 ? prev - 1 : 0));
}, 100);
};

const stopPress = () => {
if (intervalRef.current) {
clearInterval(intervalRef.current);
intervalRef.current = null;
}
};

const backgroundColor = isDarkMode ? '#121212' : '#FFFFFF';
const textColor = isDarkMode ? '#FFFFFF' : '#000000';
const buttonColor = isDarkMode ? '#333333' : '#4CAF50';

return (
<View style={[styles.container, { backgroundColor }]}>
<Text style={[styles.title, { color: textColor }]}>
Digital Counter
</Text>

<Text style={[styles.counterText, { color: textColor }]}>
{count}
</Text>

<View style={styles.row}>
<TouchableOpacity
style={[styles.button, { backgroundColor: buttonColor }]}
onPress={handleIncrement}
onLongPress={startIncrement}
onPressOut={stopPress}
delayLongPress={300}
>
<Text style={styles.buttonText}>Increment</Text>
</TouchableOpacity>

<TouchableOpacity
style={[styles.button, { backgroundColor: buttonColor }]}
onPress={handleDecrement}
onLongPress={startDecrement}
onPressOut={stopPress}
delayLongPress={300}
>

<Text style={styles.buttonText}>Decrement</Text>
</TouchableOpacity>
</View>

<TouchableOpacity
style={[
styles.button,
styles.fullButton,
{ backgroundColor: '#f44336' },
]}
onPress={handleReset}
>
<Text style={styles.buttonText}>Reset</Text>
</TouchableOpacity>

<TouchableOpacity
style={[
styles.button,
styles.fullButton,
{ backgroundColor: '#2196F3' },
]}
onPress={toggleTheme}
>
<Text style={styles.buttonText}>Toggle Theme</Text>
</TouchableOpacity>
</View>
);
}

const styles = StyleSheet.create({
container: {
flex: 1,
justifyContent: 'center',
alignItems: 'center',
padding: 20,
},

title: {
fontSize: 30,
fontWeight: 'bold',
marginBottom: 20,
},

counterText: {
fontSize: 60,
fontWeight: 'bold',
marginBottom: 30,
},

row: {
flexDirection: 'row',
marginBottom: 20,
},

button: {
paddingVertical: 12,
paddingHorizontal: 20,
borderRadius: 10,

marginHorizontal: 8,
marginVertical: 8,
},

fullButton: {
width: 200,
alignItems: 'center',
},

buttonText: {
color: '#FFFFFF',
fontSize: 18,
fontWeight: 'bold',
},
});