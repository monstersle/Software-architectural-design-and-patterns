
public class ClientManager {

	public static void main(String[] args) {

		FileProcess proceso1 = new FileProcess("Thread 1 is wrtting");
		proceso1.start();
		FileProcess proceso2 = new FileProcess("Thread 2 is writting");
		proceso2.start();
		FileProcess proceso3 = new FileProcess("Thread 3 is writting");
		proceso3.start();
		FileProcess proceso4 = new FileProcess("Thread 4 is writting");
		proceso4.start();
		FileProcess proceso5 = new FileProcess("Thread 5 is writting");
		proceso5.start();
	}
}

class FileProcess extends Thread {
	private String msgLog;

	public FileProcess(String msg) {
		this.msgLog = msg;
	}

	@Override
	public void run() {
		/* 
		long t1 = System.nanoTime();
		Logger fileLogger = FileLogger.getFileLogger();
		long t2 = System.nanoTime();
		fileLogger.log(msgLog);
		System.out.println(msgLog + ": " + (t2 - t1) + " milisegundos");
		*/
		long t1 = System.nanoTime();
		Logger fileLogger = FileLogger.getFileLogger();
		long t2 = System.nanoTime();
		fileLogger.log(msgLog);
		System.out.println(msgLog + ": " + (t2 - t1) + " milisegundos");
	}

}
